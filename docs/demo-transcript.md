# Local Release Check v0.1.0 — actual CLI demonstration

Recorded on 2026-12-29T23:29:23.579060+00:00 (Linux). Released portable zipapp and source ZIP checked against published SHA-256. All files used in this demonstration are synthetic. The visual is a timed, typographic replay of the captured output, not a simulated GUI or a benchmark.

## Python runtime

```text
$ python --version
Python 3.12.16
Exit code: 0
```

## Verified release zipapp

```text
$ python local-release-check.pyz --version
0.1.0
Exit code: 0
```

## Independent local test run

```text
$ python -m unittest discover -s tests -v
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
Ran 14 tests in 0.178s

OK
Exit code: 0
```

## Package synthetic file

```text
$ python local-release-check.pyz package staging dist/demo.zip
{
  "status": "pass",
  "files": 1,
  "archive": {
    "sha256": "6f7dd8954dad526244150ff42ee5291bae1d2831020e0f8d8bca8c6501be3237",
    "bytes": 408
  }
}
Exit code: 0
```

## Verify authentic ZIP

```text
$ python local-release-check.pyz verify dist/demo.zip
{
  "status": "pass",
  "files": 1,
  "archive": {
    "sha256": "6f7dd8954dad526244150ff42ee5291bae1d2831020e0f8d8bca8c6501be3237",
    "bytes": 408
  }
}
Exit code: 0
```

## Controlled negative case

```text
$ python -m zipfile -l dist/modified.zip
File Name                                             Modified             Size
hello.txt                                      1980-01-01 00:00:00           54
RELEASE-MANIFEST.json                          1980-01-01 00:00:00          162
extra.txt                                      2026-12-30 02:29:22           20
Exit code: 0
```

## Reject modified archive

```text
$ python local-release-check.pyz verify dist/modified.zip
{"status": "fail", "error": "manifest does not match archive contents"}
Exit code: 1
```
