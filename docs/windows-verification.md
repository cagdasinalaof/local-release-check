# Windows verification — v0.1.0

Actual local run on Windows, 30 December 2026 (TRT). The tested source archive and portable zipapp were copied from the same release assets and their SHA-256 digests checked before execution. Synthetic staging file only; no private data included. This is a transcript excerpt, not a simulated GUI or screenshot.

```text
Python 3.14.4
test_case_collision (test_releasecheck.ReleaseTests.test_case_collision) ... ok
test_existing_output (test_releasecheck.ReleaseTests.test_existing_output) ... ok
test_extra_file (test_releasecheck.ReleaseTests.test_extra_file) ... ok
test_inside_staging (test_releasecheck.ReleaseTests.test_inside_staging) ... ok
test_invalid_names (test_releasecheck.ReleaseTests.test_invalid_names) ... ok
test_missing_manifest (test_releasecheck.ReleaseTests.test_missing_manifest) ... ok
test_pack_and_verify (test_releasecheck.ReleaseTests.test_pack_and_verify) ... ok
test_reproducibility (test_releasecheck.ReleaseTests.test_reproducibility) ... ok
test_secret_rejection (test_releasecheck.ReleaseTests.test_secret_rejection) ... ok
test_size_limit (test_releasecheck.ReleaseTests.test_size_limit) ... ok
test_step_failure_stops (test_releasecheck.ReleaseTests.test_step_failure_stops) ... ok
test_step_success (test_releasecheck.ReleaseTests.test_step_success) ... ok
test_symlink_rejection (test_releasecheck.ReleaseTests.test_symlink_rejection) ... ok
test_tamper (test_releasecheck.ReleaseTests.test_tamper) ... ok

----------------------------------------------------------------------
Ran 14 tests in 0.304s

OK
0.1.0
{
  "status": "pass",
  "files": 1,
  "archive": {
    "sha256": "189cb392d3979ad013a26d5f6da7d5b5a03e06c3accb2d418eab7f3606d31b74",
    "bytes": 380
  }
}
{
  "status": "pass",
  "files": 1,
  "archive": {
    "sha256": "189cb392d3979ad013a26d5f6da7d5b5a03e06c3accb2d418eab7f3606d31b74",
    "bytes": 380
  }
}
```

First JSON: actual package command. Second JSON: actual independent verify command. This is a local functional test, not an independent third-party audit, malware check or macOS test.
