# Quick start — Local Release Check v0.1.1

Download the [portable zipapp and checksum list](https://github.com/cagdasinalaof/local-release-check/releases). It requires Python 3.10 or newer; no pip install or cloud account is required. Use a new empty demo directory and save the downloaded zipapp there.

## 1. Verify the downloaded tool

Compare its actual SHA-256 against `SHA256SUMS` from the release. On Linux run `sha256sum local-release-check-v0.1.1.pyz`; on macOS `shasum -a 256 local-release-check-v0.1.1.pyz`; on Windows PowerShell `Get-FileHash local-release-check-v0.1.1.pyz -Algorithm SHA256`. A hash comparison is not a digital signature.

## 2. Create a deliberately small, synthetic package

In the new directory, run these commands (substitute `python3` or `py -3` if appropriate):

```sh
python -c "from pathlib import Path; p=Path('staging'); p.mkdir(); (p/'hello.txt').write_text('Hello release', encoding='utf-8')"
python local-release-check-v0.1.1.pyz --version
python local-release-check-v0.1.1.pyz package staging dist/demo.zip
python local-release-check-v0.1.1.pyz verify dist/demo.zip
```

Do not overwrite an existing archive: choose another output filename for each run. For a successful verify, expect `status: pass`, a file count, SHA-256 and byte count. Failed checks give non-zero exit codes. See the [actual v0.1.0 recorded demo](demo-transcript.md), which includes a deliberately altered synthetic archive that the verifier rejects.

For optional external integrity verification, use `python local-release-check-v0.1.1.pyz verify dist/demo.zip --sha256 EXPECTED_SHA256` with a real independently trusted digest. The wheel is also available for offline installation: `python -m pip install --no-index --no-deps local_release_check-0.1.1-py3-none-any.whl`.

[Verification record](v011-test-evidence.md).

## 3. Run trusted local build/test commands

Use the [source release](https://github.com/cagdasinalaof/local-release-check/releases) to run the bundled test suite:

```sh
python -m unittest discover -s tests -v
```

For check/release, inspect and adapt [example-steps.json](../example-steps.json) to your actual local interpreter, commands and working directory. The example calls `python3`; on Windows use the interpreter that exists in your environment. Only pass `--trust-config` when you have reviewed all commands. The commands can execute arbitrary local programs with your permissions. Prepare a stable staging directory before release. The tool does not upload to GitHub, scan secrets, sign packages, or replace CI.

## More languages

- Türkçe: Arşivi indirin, SHA-256 değerini doğrulayın, örnek komutları yukarıdaki gibi çalıştırın. Yalnız güvenilen komutlara izin verin; macOS testi henüz yapılmadı.
- 简体中文：下载便携包并校验 SHA-256；按上述步骤使用仅含可发布文件的暂存目录。仅运行已审查的配置。macOS 尚未测试。
- Español: Descargue el paquete portátil y compruebe su SHA-256. Use un directorio de preparación separado y una configuración revisada. macOS aún no probado.
- 한국어: 휴대용 패키지의 SHA-256을 확인하고 위 명령을 실행하세요. 배포 전용 폴더와 검토한 구성만 사용하세요. macOS는 아직 검증되지 않았습니다.
