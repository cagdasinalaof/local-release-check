#!/usr/bin/env python3
"""Local release gate: explicit checks, reproducible ZIP, independent verification."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import struct
import re
import signal
import zlib
import subprocess
import sys
import tempfile
import time
import unicodedata
import zipfile

VERSION = "0.1.1"
MANIFEST = "RELEASE-MANIFEST.json"
CHUNK = 1024 * 1024
LIMIT = 100_000
MAX_MANIFEST = 16 * 1024 * 1024
RESERVED = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}
BLOCKED = {".git", ".env", ".ssh", ".aws", ".npmrc", ".pypirc", "id_rsa", "id_ed25519", "id_ecdsa", "id_dsa", ".netrc", "_netrc", ".git-credentials", "credentials.json"}

def safe_name(name):
    if not isinstance(name, str) or not name or "\\" in name or any(ord(c) < 32 for c in name):
        raise ValueError("unsafe name")
    parts = name.split("/")
    for p in parts:
        if (not p or p in (".", "..") or p.endswith((".", " ")) or
            any(c in p for c in ':*?"<>|') or p.split(".")[0].upper() in RESERVED or
            p.casefold() in BLOCKED or p.casefold().startswith(".env.") or
            p.casefold().endswith((".pem", ".key", ".pfx", ".p12"))):
            raise ValueError(f"unsafe or excluded path: {name!r}")
    return unicodedata.normalize("NFC", name).casefold()

def digest(stream):
    h = hashlib.sha256()
    n = 0
    while block := stream.read(CHUNK):
        h.update(block)
        n += len(block)
    return {"sha256": h.hexdigest(), "bytes": n}

def archive_info(name, *, compression=zipfile.ZIP_DEFLATED, mode=0o644):
    info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = (stat.S_IFREG | mode) << 16
    info.compress_type = compression
    return info

def unique_names(names):
    keys = set()
    for name in names:
        key = safe_name(name)
        if key in keys:
            raise ValueError(f"duplicate or case-colliding path: {name}")
        keys.add(key)
    for key in keys:
        parts = key.split("/")
        if any("/".join(parts[:i]) in keys for i in range(1, len(parts))):
            raise ValueError("file/directory collision")

def collect(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("input must be a real staging directory")
    files = []
    for directory, dirs, names in os.walk(root, followlinks=False):
        for name in dirs + names:
            path = Path(directory) / name
            relative = path.relative_to(root).as_posix()
            safe_name(relative)
            if path.is_symlink():
                raise ValueError(f"symlink refused: {relative}")
            if path.is_file():
                files.append((relative, path))
            elif not path.is_dir():
                raise ValueError(f"special file refused: {relative}")
    if not files or len(files) > LIMIT:
        raise ValueError("staging directory empty or exceeds file limit")
    unique_names([MANIFEST, *(n for n, _ in files)])
    return sorted(files)

def preflight_output(root, output):
    root, output = Path(root).absolute(), Path(output).absolute()
    if output.exists() or output.is_symlink():
        raise ValueError("output already exists")
    if output.resolve().is_relative_to(root.resolve()):
        raise ValueError("output must be outside staging")
    return root, output

def package(root, output, *, store=False):
    root, output = preflight_output(root, output)
    files = collect(root)
    if sum(path.stat().st_size for _, path in files) > 4 * 1024**3:
        raise ValueError("uncompressed size limit exceeded")
    compression = zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(prefix=".releasecheck-", dir=output.parent)
    os.close(fd)
    try:
        entries = {}
        with zipfile.ZipFile(temp, "w", compression=compression, compresslevel=6) as z:
            for name, path in files:
                if path.is_symlink() or not path.is_file():
                    raise ValueError(f"staging changed: {name}")
                h, count = hashlib.sha256(), 0
                st = path.stat()
                mode = 0o755 if st.st_mode & 0o111 else 0o644
                info = archive_info(name, compression=compression, mode=mode)
                info.file_size = st.st_size
                with path.open("rb") as src, z.open(info, "w", force_zip64=st.st_size >= zipfile.ZIP64_LIMIT) as dst:
                    while block := src.read(CHUNK):
                        h.update(block)
                        count += len(block)
                        dst.write(block)
                entries[name] = {"sha256": h.hexdigest(), "bytes": count}
            data = json.dumps({"schema": 1, "files": entries}, sort_keys=True, ensure_ascii=False, indent=2).encode("utf-8")
            if len(data) > MAX_MANIFEST:
                raise ValueError("manifest too large")
            z.writestr(archive_info(MANIFEST, compression=compression), data)
        result = verify(temp)
        # Same-directory hard-link publishes the already verified file atomically;
        # a filesystem without hard links fails safely rather than leaving a partial ZIP.
        os.link(temp, output)
        return result
    finally:
        Path(temp).unlink(missing_ok=True)

def no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def check_layout(raw, z, infos):
    # This tool accepts ordinary seekable ZIPs, including ZIP64, with contiguous
    # local records and no preamble, unlisted local record, or appended bytes.
    pos = 0
    for info in sorted(infos, key=lambda i: i.header_offset):
        if info.header_offset != pos or info.flag_bits & 8:
            raise ValueError("non-contiguous archive or unsupported data descriptor")
        raw.seek(pos)
        h = raw.read(30)
        if len(h) != 30 or h[:4] != b"PK\x03\x04":
            raise ValueError("invalid local ZIP header")
        fname, extra = struct.unpack_from("<HH", h, 26)
        pos += 30 + fname + extra + info.compress_size
    if pos != z.start_dir:
        raise ValueError("unlisted data before central directory")
    # Verify the central directory and exact ending, including ZIP64 records.
    raw.seek(z.start_dir)
    for _ in infos:
        h = raw.read(46)
        if len(h) != 46 or h[:4] != b"PK\x01\x02":
            raise ValueError("invalid central directory")
        lengths = struct.unpack_from("<HHH", h, 28)
        raw.seek(sum(lengths), os.SEEK_CUR)
    tail = raw.read(65536 + 98)
    if raw.read(1):
        raise ValueError("unexpected trailing ZIP bytes")
    if tail.startswith(b"PK\x06\x06"):
        if len(tail) < 98 or struct.unpack_from("<Q", tail, 4)[0] != 44 or tail[56:60] != b"PK\x06\x07":
            raise ValueError("unsupported ZIP64 end records")
        tail = tail[76:]
    if len(tail) < 22 or tail[:4] != b"PK\x05\x06" or len(tail) != 22 + struct.unpack_from("<H", tail, 20)[0]:
        raise ValueError("unexpected trailing ZIP bytes")

def verify(archive, *, max_bytes=4 * 1024**3, expected_sha256=None):
    if expected_sha256 is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", expected_sha256):
        raise ValueError("expected SHA-256 must be 64 hex digits")
    try:
        return _verify(archive, max_bytes=max_bytes, expected_sha256=expected_sha256)
    except (zlib.error, EOFError, struct.error, UnicodeError) as e:
        raise ValueError("invalid or damaged ZIP data") from e

def _verify(archive, *, max_bytes, expected_sha256):
    with open(archive, "rb") as raw:
        with zipfile.ZipFile(raw) as z:
            infos = z.infolist()
            names = [i.filename for i in infos]
            if len(infos) > LIMIT + 1 or MANIFEST not in names or len(infos) < 2:
                raise ValueError("invalid archive layout")
            unique_names(names)
            if any(i.orig_filename != i.filename for i in infos):
                raise ValueError("truncated or unsafe ZIP filename")
            check_layout(raw, z, infos)
            total = 0
            for i in infos:
                mode = (i.external_attr >> 16) & 0xFFFF
                if i.is_dir() or stat.S_IFMT(mode) not in (0, stat.S_IFREG) or i.flag_bits & 1:
                    raise ValueError(f"non-regular or encrypted entry: {i.filename}")
                total += i.file_size
                if total > max_bytes:
                    raise ValueError("uncompressed size limit exceeded")
            if z.getinfo(MANIFEST).file_size > MAX_MANIFEST:
                raise ValueError("manifest too large")
            doc = json.loads(z.read(MANIFEST), object_pairs_hook=no_duplicate_keys)
            if not isinstance(doc, dict) or type(doc.get("schema")) is not int or doc.get("schema") != 1 or not isinstance(doc.get("files"), dict):
                raise ValueError("invalid manifest")
            entries = doc["files"]
            if set(entries) != set(names) - {MANIFEST}:
                raise ValueError("manifest does not match archive contents")
            for name, expected in entries.items():
                if not isinstance(expected, dict) or set(expected) != {"sha256", "bytes"} or type(expected["bytes"]) is not int or expected["bytes"] < 0 or not isinstance(expected["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", expected["sha256"]):
                    raise ValueError("invalid manifest entry")
                with z.open(name) as member:
                    if digest(member) != expected:
                        raise ValueError(f"integrity mismatch: {name}")
        raw.seek(0)
        actual = digest(raw)
        if expected_sha256 is not None and actual["sha256"] != expected_sha256.lower():
            raise ValueError("external SHA-256 mismatch")
        return {"status": "pass", "files": len(entries), "archive": actual}

def run_steps(config, root):
    doc = json.loads(Path(config).read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    if not isinstance(doc, dict) or not isinstance(doc.get("steps"), list) or not doc["steps"]:
        raise ValueError("config requires non-empty steps list")
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("root must be a directory")
    validated = []
    for index, step in enumerate(doc["steps"]):
        if not isinstance(step, dict):
            raise ValueError("step must be an object")
        name, argv = step.get("name"), step.get("argv")
        if not isinstance(name, str) or not name or not isinstance(argv, list) or not argv or not all(isinstance(a, str) and a for a in argv):
            raise ValueError(f"invalid step {index + 1}")
        timeout = step.get("timeout_seconds", 300)
        if type(timeout) is not int or not 1 <= timeout <= 3600:
            raise ValueError("timeout must be 1–3600 seconds")
        validated.append((name, argv, timeout))
    report = []
    for name, argv, timeout in validated:
        started = time.monotonic()
        reason = None
        try:
            with subprocess.Popen(argv, cwd=root, shell=False, stdin=subprocess.DEVNULL,
                                  stdout=sys.stderr, stderr=sys.stderr, start_new_session=(os.name == "posix")) as proc:
                try:
                    rc = proc.wait(timeout=timeout)
                except subprocess.TimeoutExpired:
                    if os.name == "posix":
                        try:
                            os.killpg(proc.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    else:
                        proc.kill()
                    proc.wait()
                    rc, reason = -1, "timeout"
        except OSError:
            rc, reason = -1, "launch_error"
        entry = {"name": name, "exit_code": rc, "elapsed_seconds": round(time.monotonic()-started, 3)}
        if reason:
            entry["reason"] = reason
        report.append(entry)
        if rc != 0:
            return {"status": "fail", "steps": report}
    return {"status": "pass", "steps": report}

def cli(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=VERSION)
    sub = p.add_subparsers(dest="command", required=True)
    x = sub.add_parser("package", help="pack an explicitly prepared staging directory")
    x.add_argument("staging")
    x.add_argument("output")
    x.add_argument("--store", action="store_true", help="store bytes without compression")
    x = sub.add_parser("verify", help="verify archive without extracting files")
    x.add_argument("archive")
    x.add_argument("--sha256", help="expected archive digest from a trusted independent source")
    x = sub.add_parser("check", help="run explicitly trusted local build/test commands")
    x.add_argument("config")
    x.add_argument("--root", default=".")
    x.add_argument("--trust-config", action="store_true", required=True, help="acknowledge that config executes local programs")
    x = sub.add_parser("release", help="run trusted checks, then package and verify")
    x.add_argument("config")
    x.add_argument("staging")
    x.add_argument("output")
    x.add_argument("--store", action="store_true", help="store bytes without compression")
    x.add_argument("--root", default=".")
    x.add_argument("--trust-config", action="store_true", required=True)
    try:
        a = p.parse_args(argv)
        if a.command == "package":
            result = package(a.staging, a.output, store=a.store)
        elif a.command == "verify":
            result = verify(a.archive, expected_sha256=a.sha256)
        else:
            if a.command == "release":
                preflight_output(a.staging, a.output)
            result = run_steps(a.config, a.root)
            if a.command == "release" and result["status"] == "pass":
                result["package"] = package(a.staging, a.output, store=a.store)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == "pass" else 1
    except (ValueError, OSError, zipfile.BadZipFile, RuntimeError, NotImplementedError) as e:
        print(json.dumps({"status": "fail", "error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(cli())
