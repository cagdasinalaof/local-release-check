# Local Release Check — 中文说明

> 文档对应 v0.1.1；命令行输出为英文，尚未实现界面本地化。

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

[快速开始](quickstart.md) · [实际测试记录](demo-transcript.md) · [下载](https://github.com/cagdasinalaof/local-release-check/releases) · [English README](../README.md)

**v0.1.1:** Linux 27/27 通过；Windows 26 通过、1 项 POSIX 权限测试跳过；macOS 未测试。改进损坏 ZIP 与 JSON 错误处理；支持离线 wheel 安装、可信外部 SHA-256 校验和不压缩 ZIP 选项。

[Verification record / Test evidence](v011-test-evidence.md)
