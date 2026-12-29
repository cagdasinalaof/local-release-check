# Support and FAQ

Local Release Check v0.1.1 is an early MIT-licensed public preview. There is no paid support or guaranteed response time.

- **Installation and use:** [Quick start](docs/quickstart.md) and [release files](https://github.com/cagdasinalaof/local-release-check/releases).
- **Bug or feature request:** [GitHub Issues](https://github.com/cagdasinalaof/local-release-check/issues). Use the supplied templates; include a small safe synthetic reproduction, Python and OS version.
- **Security:** use the private reporting route described in [SECURITY.md](SECURITY.md). Do not post secrets, private release artifacts or confidential configurations.
- **Translations:** English README is the canonical documentation; the Turkish, Chinese, Spanish and Korean guides track the same release. A changed capability or limit must be reflected in all five languages.

## Frequently asked questions

**Does it replace GitHub Actions, act or code signing?** No. It is a prepublication gate for reviewed local commands and a prepared ZIP. CI and trusted signatures remain distinct controls.

**Can I use it without internet or a GitHub account?** Yes, after obtaining the Python 3.10+ zipapp. The CLI itself does not require network access. The commands you choose to execute can use networks or modify your own files; inspect the configuration.

**Does it create an installer or upload my files?** No. It packages the developer-prepared staging directory into a ZIP and verifies it; you choose where and whether to publish.

**Does it prove the publisher's identity or scan malware/secrets?** No. The internal manifest checks archive membership and contents but is not authentication or a security scanner. Compare a digest obtained via a trusted independent channel.

**Which platforms have been tested?** Linux passed all 27 tests; Windows passed 26, with one POSIX-only test skipped. Offline wheel installation and verification passed in both environments. See the [verification record](docs/v011-test-evidence.md). macOS and production-scale performance remain unverified; documentation languages are not CLI localisation.

**How do I get involved?** Report reproducible issues, contribute regression tests or supply a verified independent platform report. See [CONTRIBUTING.md](CONTRIBUTING.md). The separate Manifund research link on the README is voluntary research support, not a commercial support plan for this CLI.
