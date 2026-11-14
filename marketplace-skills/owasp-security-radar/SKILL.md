---
name: owasp-security-radar
description: Beginner-friendly security audit of a design or code change against the OWASP Top 10 - injection, path traversal, broken authentication, hardcoded secrets, IDOR, XSS and CSRF. Explains each risk as a plain-English attack story with a real-world analogy and gives the concrete defense. Use when the user asks "is this secure", "security check", "audit for vulnerabilities", or before shipping code that handles user input, files, auth, or secrets.
license: MIT
metadata:
  author: Not Your Vibe (github.com/apinee/not_ur_vibe)
  version: "1.0.0"
---

# OWASP Security Radar

Audit a design or code change for common web vulnerabilities and teach the developer why each one matters.

## Steps

1. **Map trust boundaries.** List where untrusted data enters (HTTP params/body/headers, files, CLI args, env, third-party APIs) and where it reaches something dangerous (SQL, shell, file system, HTML output, auth decisions, logs).
2. **Sweep each class** using [references/security.md](references/security.md):
   - Injection (SQL, shell, template)
   - Path traversal and arbitrary file access
   - Broken authentication and sessions (password hashing, token expiry, cookie flags, rate limits)
   - Hardcoded secrets and information leakage (keys in code, stack traces or tokens in logs/responses)
   - IDOR / missing ownership checks
   - XSS and CSRF
   - Also note unsafe deserialization (`eval`, `pickle.loads`, unsafe YAML) and outdated dependencies if visible.
3. **Confirm, don't guess.** Trace the actual data flow to the sink before reporting. Mark anything you could not confirm as "Needs check".
4. **Report:**

```text
✦ Security radar: <scope>

[Critical|High|Medium|Low] <vulnerability> — file:line
  Attack story: <how an attacker would exploit it, in plain English>
  Analogy: <real-world comparison, see references/analogies.md>
  Defense: <specific fix, e.g. parameterized query, resolve path under an allowed root>

Clear: <classes checked with no findings>
```

## Rules

- Defensive only: describe attacks enough to understand them, never write working exploit payloads against real systems.
- Never print secret values you find; show the file and line, and tell the user to rotate them.
- Prefer the framework's built-in protections over hand-rolled ones.
