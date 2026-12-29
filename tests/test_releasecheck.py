import json
from pathlib import Path
import stat
import sys
import tempfile
import unittest
import zipfile

from releasecheck import package, verify, run_steps, MANIFEST, safe_name

class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.stage = self.root / "stage"
        self.stage.mkdir()
        (self.stage / "app.txt").write_text("hello", encoding="utf-8")

    def test_pack_and_verify(self):
        result = package(self.stage, self.root / "a.zip")
        self.assertEqual(result, verify(self.root / "a.zip"))
        self.assertEqual(result["files"], 1)

    def test_reproducibility(self):
        a = package(self.stage, self.root / "a.zip")
        b = package(self.stage, self.root / "b.zip")
        self.assertEqual(a["archive"], b["archive"])

    def test_existing_output(self):
        out = self.root / "a.zip"
        out.write_bytes(b"old")
        with self.assertRaises(ValueError):
            package(self.stage, out)
        self.assertEqual(out.read_bytes(), b"old")

    def test_inside_staging(self):
        with self.assertRaises(ValueError):
            package(self.stage, self.stage / "a.zip")

    def test_secret_rejection(self):
        (self.stage / ".env").write_text("fake")
        with self.assertRaises(ValueError):
            package(self.stage, self.root / "a.zip")

    def test_symlink_rejection(self):
        try:
            (self.stage / "link").symlink_to(self.stage / "app.txt")
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        with self.assertRaises(ValueError):
            package(self.stage, self.root / "a.zip")

    def test_invalid_names(self):
        for value in ("../x", "/x", "a/../x", "a\\b", "C:foo", "NUL.txt", "a/", "a."):
            with self.subTest(value=value), self.assertRaises(ValueError):
                safe_name(value)

    def test_missing_manifest(self):
        out = self.root / "bad.zip"
        with zipfile.ZipFile(out, "w") as z:
            z.writestr("file.txt", "hello")
        with self.assertRaises(ValueError):
            verify(out)

    def test_tamper(self):
        out = self.root / "a.zip"
        package(self.stage, out)
        with zipfile.ZipFile(out) as z:
            manifest = z.read(MANIFEST)
        bad = self.root / "bad.zip"
        with zipfile.ZipFile(bad, "w") as z:
            z.writestr("app.txt", "changed")
            z.writestr(MANIFEST, manifest)
        with self.assertRaisesRegex(ValueError, "mismatch"):
            verify(bad)

    def test_extra_file(self):
        out = self.root / "a.zip"
        package(self.stage, out)
        with zipfile.ZipFile(out, "a") as z:
            z.writestr("extra.txt", "extra")
        with self.assertRaises(ValueError):
            verify(out)

    def test_case_collision(self):
        out = self.root / "bad.zip"
        with zipfile.ZipFile(out, "w") as z:
            z.writestr("A.txt", "a")
            z.writestr("a.txt", "b")
            z.writestr(MANIFEST, "{}")
        with self.assertRaisesRegex(ValueError, "colliding"):
            verify(out)

    def test_size_limit(self):
        out = self.root / "a.zip"
        package(self.stage, out)
        with self.assertRaisesRegex(ValueError, "size limit"):
            verify(out, max_bytes=1)

    def test_step_failure_stops(self):
        config = self.root / "steps.json"
        config.write_text(json.dumps({"steps": [
            {"name": "fail", "argv": [sys.executable, "-c", "raise SystemExit(7)"]},
            {"name": "never", "argv": [sys.executable, "-c", "raise SystemExit(0)"]}]}))
        result = run_steps(config, self.root)
        self.assertEqual(result["status"], "fail")
        self.assertEqual(len(result["steps"]), 1)
        self.assertEqual(result["steps"][0]["exit_code"], 7)

    def test_step_success(self):
        config = self.root / "steps.json"
        config.write_text(json.dumps({"steps": [{"name": "ok", "argv": [sys.executable, "-c", "pass"]}]}))
        self.assertEqual(run_steps(config, self.root)["status"], "pass")

if __name__ == "__main__":
    unittest.main()
