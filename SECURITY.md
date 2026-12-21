# Security Policy

## Supported Versions

This is a research / lab repository. Only the latest commit on `main` is considered current.

## Reporting a Vulnerability

Please do **not** open public issues for security-sensitive findings.

Report privately via GitHub Security Advisories (preferred) or by contacting the repository owner directly.

Include:
- Description of the issue
- Steps to reproduce
- Potential impact
- Suggested fix if available

We will acknowledge reports and work on remediation as resources allow.

## Scope Notes

- This project is modular research code (LQMB parsing, metadata inspection, ML-KEM attestation fallback, visualization).
- It does **not** implement a FIPS-validated cryptographic module.
- `liboqs-python` is an optional research wrapper; the primary path falls back to SHA-256 digest attestation when unavailable.
- Do not feed untrusted `.ips` files from untrusted sources into production pipelines without additional sanitization and isolation.
- Generated plots and attestation JSON may contain derived metadata; treat outputs as potentially sensitive.

## Secure Parameters & Artifacts (Fork / Share Rules)

When forking or sharing this repository:

- Never commit real device `.ips` crash logs or telemetry.
- Never commit private keys, certificates, `.env` files, or live shared secrets.
- Never publish generated attestation records or plots that contain live or private data.
- Keep all sensitive parameters outside the public tree.

See [NOTICE](NOTICE) for the full set of license and sharing terms. The NoDerivatives and NonCommercial conditions of CC BY-NC-ND 4.0 apply.

## Dependency Security

Dependencies are declared in `pyproject.toml`. Prefer installing into isolated virtual environments. Enable Dependabot alerts and review updates before merging.
