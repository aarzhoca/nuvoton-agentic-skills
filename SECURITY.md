# Security

Skills can include scripts that agents execute, so every change is reviewed as code.

- Scripts must be readable, minimal, and avoid network downloads of executables.
- No credentials, tokens or private keys in the repo; CI scans for them.
- Destructive device actions require explicit user confirmation.

Report vulnerabilities privately to the repository owner through GitHub's private vulnerability reporting (enable it in repo settings) rather than a public issue.
