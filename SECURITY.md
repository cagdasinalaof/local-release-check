# Security and limitations

Local Release Check is an early preview for stable, developer-prepared local release files. Check/release runs explicitly trusted commands with the invoking user's permissions and does not run a shell. Review the entire config. Child output goes to stderr. POSIX timeout terminates the launched process group; Windows only terminates the direct child; independently spawned processes may survive.

The v0.1.1 verifier checks ZIP layout, membership, uncompressed size limits and SHA-256 content without extracting. It accepts a constrained seekable ZIP format (including ZIP64; actual large-file compatibility remains pending). It refuses preambles, unlisted gaps, appended payloads, encrypted/nonregular entries and data descriptors; other ZIP dialects are not promised. Empty directories are omitted. Atomic output publication requires a filesystem supporting same-directory hard links.

An embedded manifest is not a signature; metadata not covered by the manifest may change without detection. Compare the archive hash obtained from an independent trusted channel with `verify --sha256`. Filename exclusions do not guarantee absence of secrets or malicious content. Do not use with an untrusted concurrent staging directory. Keep proprietary files out of reports.

Report suspected vulnerabilities privately via GitHub's private reporting tool if available; otherwise request a private contact route without disclosing vulnerability or credentials in public. No security certification or guaranteed response is claimed. Prefer the latest preview over v0.1.0 for the hardening fixes.
