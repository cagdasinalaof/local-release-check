# Changelog

## 0.1.1 — reliability and archive hardening preview
- Clean machine-readable JSON, controlled errors for malformed ZIPs, stricter archive structure checks and optional external SHA-256 verification.
- Improved command/configuration error handling, atomic output publication and preservation of POSIX executable permission.
- Optional uncompressed storage, portable zipapp, source ZIP and standard Python wheel.
- 27 regression tests; Linux 27 passed, Windows 26 passed and one POSIX-only skip. macOS remains untested.
- Five-language documentation and separate historical demo evidence.

## 0.1.0 — initial public preview
- Explicit local check, package, verify and all-in-one release commands.
- ZIP manifest, SHA-256, case-collision and unsafe-name checks.
- Python zipapp and source package; no native executable claimed.
- English, Turkish, Simplified Chinese, Spanish and Korean documentation.
- Linux verification; further OS and independent security testing pending.
