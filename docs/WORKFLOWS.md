# Automation and security checks

| Workflow | Verification |
|---|---|
| ci.yml | Actual GNU Octave regressions and complete runner; Node mathematics; Python syntax, scope and links; staged Chromium; exact source archive verification on main |
| codeql.yml | JavaScript/TypeScript, Python and GitHub Actions analysis, with current SARIF finding gate |
| dependency-audit.yml | Advisory audit of resolved browser test tooling |
| secret-scan.yml | Redacted Gitleaks scan of reachable history |
| pages.yml | Main pushes or manual dispatch after successful exact-SHA push gates; stage, test, deploy and live verification |

Review Dependabot proposals on their current heads. The combined actions upgrade PR #3 passed all four checks and was merged; new main changes must be tested again. Permissions are read-only by default; the deploy job alone receives Pages and OIDC permissions, while CodeQL receives scoped security-events access. The CI dependency scan does not cover all native GNU Octave libraries, image codecs, browser binaries or operating-system packages. CodeQL is not a MATLAB analyzer. Native repository alert status and branch protection must be reviewed separately by an administrator.

The deployment remains gated on Pages settings and exact current commit checks. See [release process](RELEASE.md) and [testing](TESTING.md).
