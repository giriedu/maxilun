# Security Policy

## Supported Versions

Security fixes are applied to the latest minor release on the `main` branch.

| Version | Supported |
|---|---|
| `1.3.x` | Yes |
| `< 1.3.0` | No |

## Scope

This policy covers:
- The Maxilun Python CLI (`cli.py`) and agent runtime (`harness/`)
- All 28 skills and scripts under `skills/`
- Knowledge Graph scanners and HTTP lens (`skills/maxilun-knowledge-graph/`)
- Installer and validation tooling under `scripts/`
- Vendored components under `vendor/100x/`

## Reporting a Vulnerability

Do **not** open a public GitHub issue for security vulnerabilities.

Instead, report privately through one of these channels:
1. **GitHub Private Vulnerability Reporting**: use the **Security** tab (`https://github.com/giriedu/maxilun/security/advisories/new`).
2. **Direct Maintainer Email**: send a report to `shalahuddingiripamungkas@gmail.com` with subject prefix `[SECURITY] maxilun: <short summary>`.

Include in your report:
- Affected file path(s), symbol name(s), or command invocation
- Step-by-step reproduction instructions or a minimal proof-of-concept
- Potential impact (e.g., arbitrary file access, command injection, secret exposure, XSS in generated HTML)
- Any suggested fix or mitigation

## Response Timeline

- **Acknowledgment**: within 3 business days
- **Initial triage and severity assessment**: within 7 business days
- **Fix and coordinated disclosure**: target within 30 days for confirmed high/critical issues

## Disclosure Policy

Please allow maintainers time to prepare and release a fix before public disclosure. Credit will be given to reporters in the release advisory unless anonymity is requested.

