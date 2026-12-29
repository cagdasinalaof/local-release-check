# Local Release Check

Offline-first, dependency-free Python CLI for local release checks, ZIP packaging and SHA-256 verification. Python 3.10 or later is required. MIT licence.

[Project documentation](https://github.com/cagdasinalaof/local-release-check) · [Release files](https://github.com/cagdasinalaof/local-release-check/releases) · [Security policy](https://github.com/cagdasinalaof/local-release-check/blob/main/SECURITY.md).

The approved local commands are executed with your permissions; review all configuration first. Build/test subprocess output goes to stderr, while successful check/release reports use JSON stdout. The verifier checks a prepared ordinary seekable ZIP (including ZIP64, subject to current tested limits), without extracting files. Compare the archive's SHA-256 from a separate trusted channel; use `verify --sha256 EXPECTED_SHA256`. This is not a digital signature, malware scanner or secret scanner.

```sh
local-release-check --help
local-release-check package staging dist/my-app.zip --store
local-release-check verify dist/my-app.zip
```

Prepare staging first; output must not exist and must be outside the staging tree. The optional uncompressed `--store` mode provides stronger reproducibility across Python builds for identical file names, content and executable flags; compressed ZIP bytes may differ by zlib implementation. Empty directories are omitted. Atomic publication requires a same-filesystem hard link; filesystems without support fail safely. Windows timeout handling terminates the direct child only. macOS and real large-file tests remain open.

The software is an early public preview, not a certified release-security product.
