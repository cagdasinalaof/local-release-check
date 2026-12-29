# Local Release Check

**Test locally. Package deliberately. Verify before publishing.**

A lightweight, offline-first release gate for developers who want evidence before uploading build artifacts. No external runtime dependencies, no hosted service, no automatic GitHub upload. Python 3.10+.

> **Status:** Early v0.1.0 prototype. Linux tests have run; Windows and macOS still require independent validation. The tool does not replace CI or code signing.

<details open>
<summary>🇬🇧 English</summary>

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

请先审查配置并替换示例命令，且只将允许公开发布的文件放入暂存目录。Windows 可使用 `py -3` 或 `python`。本工具不是恶意软件或密钥扫描器，也不提供数字签名；哈希清单不能单独证明发布者身份。请通过可信的独立渠道发布哈希值。当前为早期原型，Linux 已测试，Windows 和 macOS 尚待独立验证。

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

Örnek komutları kendi projenize uyarlayın; yalnız inceleyip güvendiğiniz yapılandırmaları çalıştırın. Dağıtım klasöründe sadece paylaşılması uygun dosyalar bulunmalıdır. Windows'ta `py -3` veya `python` kullanılabilir. Araç, zararlı yazılım/gizli bilgi tarayıcısı ya da dijital imza değildir. Manifest tek başına yayıncının kimliğini kanıtlamaz; arşiv özetini güvenilir ayrı bir kanaldan paylaşın. Erken aşamadaki bu sürüm Linux'ta test edildi; Windows ve macOS doğrulaması bekliyor.

</details>

## Contributing

Issues, reproducible failing tests, accessibility and cross-platform reports are welcome. Never include credentials or private files in a report. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Licence

[MIT](LICENSE) · Maintainer: Çağdaş İNAL.
