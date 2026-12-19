# Security Policy

Report vulnerabilities privately through GitHub, not in a public issue or pull request:

1. Open the repository's [Security tab](https://github.com/mikejhill/codapact-rouvy/security).
2. Select **Report a vulnerability**.
3. Describe the issue, the affected version, the steps to reproduce it, and the impact.

Only the latest release receives fixes, on a best-effort basis.

In scope: the sign-in in `handlers/account.py` (the password, the session cookies, and the
headers ROUVY assigns), anything that sends one of them to a host other than
`https://riders.rouvy.com`, and anything that shows one in output or errors.

Out of scope: ROUVY's own service (contact [ROUVY](https://support.rouvy.com/)) and the
generator (report it to [Codapact](https://github.com/mikejhill/codapact/security)).
