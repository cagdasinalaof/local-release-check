# Local Release Check

[![MIT](https://img.shields.io/badge/License-MIT-2c8c76)](LICENSE) [![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)](https://www.python.org/) [![Release](https://img.shields.io/badge/Release-v0.1.0-304b65)](../../releases)

**Test locally. Package deliberately. Verify before publishing.**

A lightweight, offline-first release gate for developers who want evidence before uploading build artifacts. No external runtime dependencies, no hosted service, no automatic GitHub upload. Python 3.10+.

> **Status:** Early v0.1.0 prototype. Linux and Windows local tests passed; macOS and independent review remain pending. The tool does not replace CI or code signing.

<details open>
<summary>🇬🇧 English</summary>

### Why another release tool?

CI is valuable, but not every local iteration needs a remote runner. Local Release Check complements CI: it separates the verification of the commands you trust from inspection of the actual deliverable. Unlike a workflow emulator, it intentionally does not pretend to implement GitHub Actions. Keep cross-platform CI for final releases and use real signing where authenticity matters.

| Stage | Evidence | Failure behaviour |
|---|---|---|
| Check | Exit codes and duration | Stop on the first failure |
| Package | Explicit staged files and hashes | Refuse unsafe paths and existing output |
| Verify | Exact archive membership, CRC and SHA-256 | Report failure without extraction |

### What it does
- Runs explicitly trusted local build or test commands and stops on failure.
- Packages a dedicated staging directory with a SHA-256 file manifest.
- Verifies ZIP contents without extracting them; detects missing, extra, altered, duplicate or unsafe paths.
- Produces a JSON result and an archive hash suitable for independent release checks.

### Quick start

```sh
python3 releasecheck.py --help
python3 releasecheck.py check example-steps.json --trust-config
python3 releasecheck.py package staging dist/my-app.zip
python3 releasecheck.py verify dist/my-app.zip
```

One command for the whole workflow, after creating a staging directory and adapting the trusted build/test configuration:

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
```

On Windows, use `py -3` or `python` instead of `python3` as appropriate. Commands in the example configuration are only illustrative; substitute your own local executable and arguments. Prepare the staging directory with distributable files only.

### What it does not do
It is not a GitHub Actions emulator, malware scanner, secret scanner, package signature or an authenticity proof. An internal hash manifest detects accidental or unauthorised changes relative to that manifest, but an attacker could replace both. Publish the archive digest through a trusted independent channel or use a signature. A conservative filename denylist is a backup, not a substitute for auditing staging. Only execute a configuration you have reviewed. Use a stable, trusted staging folder; concurrent changes and adversarial local filesystem races are outside the current threat model.

### Downloads and checksums

Use the release page to obtain the portable Python zipapp, source ZIP and checksum list. The zipapp requires Python 3.10+; it is not an installer or native binary. Compare the downloaded file hash against the trusted release checksum before use. For example: `sha256sum local-release-check.pyz` (Linux), `shasum -a 256 local-release-check.pyz` (macOS), or `Get-FileHash local-release-check.pyz -Algorithm SHA256` (PowerShell). Run `python local-release-check.pyz --help`.

### Tests
```sh
python3 -m unittest discover -s tests -v
```

</details>

<details>
<summary>🇨🇳 简体中文 / 简体中文说明</summary>

### 本项目的目标
在上传发布文件前，本地完成构建、测试、打包和完整性验证，减少不必要的云端 CI 调用。仅使用 Python 标准库，运行时不依赖云服务。

- 执行明确受信任的构建或测试命令；失败时立即停止。
- 为指定的发布暂存目录生成 ZIP 和 SHA-256 文件清单。
- 不解压即可核验 ZIP 文件，拒绝缺失、多余、篡改、重复或不安全的路径。
- 输出 JSON 验证结果及压缩包哈希值。

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

请先审查配置并替换示例命令，且只将允许公开发布的文件放入暂存目录。Windows 可使用 `py -3` 或 `python`。本工具不是恶意软件或密钥扫描器，也不提供数字签名；哈希清单不能单独证明发布者身份。请通过可信的独立渠道发布哈希值。当前为早期原型，Linux 和 Windows 本地测试通过；macOS 尚待验证。

</details>

<details>
<summary>🇹🇷 Türkçe</summary>

### Amaç
Yayın dosyasını GitHub'a yüklemeden önce yerel derleme, test, paketleme ve bütünlük doğrulamasını tek akışta tamamlamak; gereksiz bulut CI çalıştırmalarını azaltmak. Python standart kütüphanesi dışında çalışma zamanı bağımlılığı yoktur.

- Açıkça güvenilen yerel derleme ve test komutlarını çalıştırır; hata varsa durur.
- Dağıtıma ayrılmış klasörden ZIP ve SHA-256 dosya manifesti oluşturur.
- Arşivi çıkarmadan eksik, fazla, değiştirilmiş, çakışan ve güvensiz dosya yollarını denetler.
- JSON doğrulama sonucu ve arşiv özeti verir.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

Örnek komutları kendi projenize uyarlayın; yalnız inceleyip güvendiğiniz yapılandırmaları çalıştırın. Dağıtım klasöründe sadece paylaşılması uygun dosyalar bulunmalıdır. Windows'ta `py -3` veya `python` kullanılabilir. Araç, zararlı yazılım/gizli bilgi tarayıcısı ya da dijital imza değildir. Manifest tek başına yayıncının kimliğini kanıtlamaz; arşiv özetini güvenilir ayrı bir kanaldan paylaşın. Erken aşamadaki bu sürüm Linux ve Windows yerel testleri geçti; macOS doğrulaması bekliyor.

</details>

<details>
<summary>🇪🇸 Español</summary>

### Propósito
Local Release Check es una herramienta ligera que permite ejecutar comprobaciones locales explícitamente autorizadas, preparar un ZIP de publicación y verificar su integridad sin extraerlo. Complementa la integración continua; no emula GitHub Actions ni sustituye las pruebas en distintas plataformas.

- Ejecuta comandos de compilación y pruebas de confianza; se detiene ante un fallo.
- Empaqueta un directorio de preparación específico y crea un manifiesto SHA-256.
- Comprueba que no falten ni sobren archivos, que no se hayan modificado y que las rutas sean seguras.
- Genera un resultado JSON con el resumen de la verificación.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

Revise la configuración y adapte los comandos al proyecto antes de ejecutarlos. Incluya en el directorio de preparación únicamente archivos destinados a la distribución. La aplicación portátil .pyz requiere Python 3.10 o posterior; compruebe su SHA-256 con el archivo de sumas de la versión publicada. Este prototipo no analiza malware ni secretos y no proporciona firma digital. El manifiesto por sí solo no demuestra la autenticidad del editor. Pruebas locales superadas en Linux y Windows; macOS aún no probado.

</details>

<details>
<summary>🇰🇷 한국어</summary>

### 프로젝트 소개
Local Release Check는 공개 배포 전에 로컬 빌드 및 테스트, 패키징, 무결성 검증을 수행하는 경량 도구입니다. 클라우드 CI를 대체하지 않고 보완하며, GitHub Actions 에뮬레이터가 아닙니다. Python 표준 라이브러리만 사용합니다.

- 신뢰할 수 있는 빌드 및 테스트 명령을 실행하고 실패하면 즉시 중단합니다.
- 배포용 준비 디렉터리를 ZIP으로 묶고 SHA-256 파일 매니페스트를 생성합니다.
- 압축을 풀지 않고 누락, 추가, 변경, 중복 파일 및 안전하지 않은 경로를 확인합니다.
- JSON 검증 결과와 압축 파일의 해시를 출력합니다.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

실행 전에 구성 파일을 검토하고 프로젝트에 맞게 명령을 수정하세요. 배포 가능한 파일만 준비 디렉터리에 포함해야 합니다. 휴대용 .pyz 파일은 Python 3.10 이상이 필요하며, 릴리스 페이지의 SHA-256 체크섬과 비교하여 확인할 수 있습니다. 이 도구는 악성코드 검사기, 비밀정보 검사기 또는 디지털 서명 도구가 아닙니다. 매니페스트만으로 배포자의 진위를 증명할 수 없습니다. Linux 및 Windows 로컬 테스트 통과, macOS 미검증.

</details>

## Workflow at a glance

![Five-stage conceptual workflow infographic](docs/release-process-diagram.png)

*NotebookLM-generated conceptual diagram reviewed against the actual tool. Icons, example hashes and approval symbols are illustrative, not console output or signatures. The developer prepares staging and chooses whether to publish; Local Release Check performs no upload. For real test output, see the evidence section below.*

```mermaid
flowchart LR
    A[Trusted build and test commands] --> B{Checks pass?}
    B -- No --> X[Stop and report failure]
    B -- Yes --> C[Developer-prepared staging files]
    C --> D[ZIP plus SHA-256 manifest]
    D --> E{Verify exact ZIP contents}
    E -- Fail --> X
    E -- Pass --> F[JSON result and archive hash]
    F --> G[Human reviews and decides on publication]
```

<details>
<summary>View the conceptual mind map</summary>

![NotebookLM-generated conceptual map of documented features and test status](docs/release-mind-map.png)

*Conceptual documentation generated in NotebookLM from public project facts and reviewed against the implementation. This is not a software UI screenshot.*

</details>

### Complementary tools — not a benchmark

| Tool | Primary use | Where it runs | Packaging focus |
|---|---|---|---|
| Local Release Check | Explicit local checks and final ZIP integrity gate | Local Python, no external runtime dependencies | Built-in ZIP manifest and verification |
| [act](https://github.com/nektos/act) | Run GitHub Actions workflows locally | Typically Docker; supported host runner options | Runs packaging actions defined by the workflow |
| [GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions) | Repository event-driven automation and CI/CD | GitHub-hosted or self-hosted runners | Workflow-defined builds, tests and packaging |

Use these together where useful. No comparative benchmark or cost-saving figure is claimed.

## Verified evidence — not a mock-up

![Actual Windows PowerShell run: 14 tests passed and archive verification succeeded](docs/windows-verification.png)

*Owner-captured screenshot of the actual Windows rerun (Python 3.14.4; 14/14 passed, archive verification status pass). It is not a simulated interface.*

Actual execution on Linux with Python 3.12.16, 29 December 2026 UTC:

| Check | Observed result |
|---|---|
| Unit tests | 14/14 passed |
| Portable zipapp version | 0.1.0 |
| Package + verification | Passed using synthetic staged file |
| SHA-256 mismatch / extra file / unsafe path | Rejected in unit tests |
| Windows · Python 3.14.4 | 14/14 passed; portable package and verify passed |
| macOS | Not tested |

[Read the actual Windows console transcript](docs/windows-verification.md). The Linux test transcript is provided in the release assets. Windows was retested locally using the exact downloaded source archive and portable zipapp; this result was obtained after the source archive was produced and is recorded in the release notes. For the actual console, run the commands in Quick start; no simulated GUI screenshot is provided.

## Roadmap

- Independent Windows and macOS verification.
- Signed release provenance and externally trusted checksums.
- Richer reports and opt-in framework examples.
- Cross-platform packaging improvements, with compatibility evidence.

## Contributing

Issues, reproducible failing tests, accessibility and cross-platform reports are welcome. Never include credentials or private files in a report. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Licence

[MIT](LICENSE) · Maintainer: Çağdaş İNAL.
