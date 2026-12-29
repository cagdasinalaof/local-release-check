# Local Release Check v0.1.1 — local verification record

Recorded 29–30 December 2026. These are local execution results, not GitHub Actions results or a security certification.

| Environment | Unit/regression tests | Clean wheel installation |
|---|---|---|
| Linux · Python 3.12.16 | 27 passed | Passed |
| Linux · Python 3.13.5 | 27 passed | — |
| Windows · Python 3.14.4 | 26 passed, 1 POSIX permission test skipped | Passed |
| macOS | Not tested | Not tested |

The final wheel was installed offline with no dependencies into disposable environments on Linux and Windows; the CLI ran, verified a synthetic archive and was removed. The portable zipapp reports version 0.1.1. The source ZIP's ten staged files were checked against its manifest. The regression suite checks malformed ZIP layouts and corruption with a trusted external digest, configuration validation, timeouts, output publication, filename protections, and ZIP64 behaviour at a deliberately lowered threshold.

A small synthetic file containing `Synthetic archive test\n` (UTF-8, LF, no BOM) produced the same 425-byte ZIP using uncompressed storage on both operating systems: SHA-256 `05591b3f50c697b0dadb0b584e7c01c470dad7ab58cab74731b9f49fac05fb07`. Verification with an incorrect expected digest failed with exit code 1. This is a fixture result, not a universal reproducibility guarantee.

Before the patch, malformed ZIP input, prefixed ZIP data, mixed JSON/stdout and lost POSIX executable permissions were reproduced. Regression tests now cover these cases. No claim is made about actual archives >2 GiB, macOS, minimum-version execution on the new revision, Windows descendant-process termination, hostile concurrent filesystem changes, arbitrary ZIP formats, encryption, universal reproducibility or security certification. Atomic publication requires filesystem hard-link support; compressed bytes can vary with zlib versions. Empty directories are omitted. Use reviewed staging files and configurations only; independently trusted archive digests or signatures are essential for authenticity.

The original [v0.1.0 recording](demo-transcript.md) and [Windows screenshot](windows-verification.md) are historical evidence, not v0.1.1 execution records.
