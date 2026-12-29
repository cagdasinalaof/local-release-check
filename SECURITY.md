# Security and limitations

Local Release Check operates on a stable staging directory prepared by the
local operator. It does not execute files inside a ZIP. The check/release
commands execute only the explicitly trusted configuration, without a shell.
A malicious configuration can still execute arbitrary local programs.

An embedded manifest is not a digital signature. Verify an expected archive
digest from a trusted separate source. Staging must be independently audited
before use; the filename exclusions do not guarantee that all secrets are
absent. Do not use this prototype to process untrusted, concurrently modified
local directories. Never disclose sensitive data in an issue. For a suspected
security issue, use GitHub's private vulnerability reporting if available;
otherwise open a non-sensitive issue requesting a private contact route.
