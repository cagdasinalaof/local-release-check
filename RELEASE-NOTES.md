# v0.1.1 — release integrity and CLI hardening (preview)

- Clean JSON reports: child output routed to stderr, full config prevalidation, preflight output path, distinguish process timeout and launch errors.
- Refuse non-contiguous, prefixed or appended ZIP records; damaged compressed data is handled without a raw zlib traceback. Optional expected SHA-256 checks archive bytes from a separate trusted channel.
- Optional uncompressed deterministic packaging, normalised executable permissions, low-threshold ZIP64 regression, exclusive atomic publication.
- Additional sensitive filename patterns. This is not a secret scanner; legitimate filenames can be excluded.
- Portable Python zipapp and installable, dependency-free wheel. No PyPI publication or hosted service.

## Evidence and limitations
Local tests: Linux Python 3.12.16 and 3.13.5, 27 passed on each; Windows Python 3.14.4, 26 passed, 1 POSIX execute-permission test skipped, 0 failed. Portable zipapp, source manifest and wheel install/use/uninstall checked on Linux/Windows. A synthetic uncompressed ZIP produced matching SHA-256 on both platforms. The project remains a preview: macOS, Python 3.10/3.11 with this specific version, real >2 GiB files, independent re-review of the patched runtime and Windows descendant-process termination remain unverified. The ZIP supports a constrained seekable layout, not every ZIP dialect; filesystems without hard links fail safe; empty directories are omitted. Internal manifest is not authenticity, signing or adversarial filesystem protection.

Older v0.1.0 tag and release artifacts remain unchanged.
