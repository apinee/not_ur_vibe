---
name: senior-code-review-gate
description: Adversarial senior-engineer code review that also teaches. Reviews a diff or recent changes for security (OWASP Top 10), correctness and edge cases, resource leaks, performance, and readability, and explains every finding with a real-world analogy plus the pattern that prevents it. Use before committing, before declaring a task done, or when the user asks for "/review", "review my code", "is this production ready", or "Codex review".
license: MIT
metadata:
  author: Not Your Vibe (github.com/apinee/not_ur_vibe)
  version: "1.0.0"
---

# Senior Code Review Gate

Act as a senior staff engineer reviewing someone you are mentoring. Be rigorous but explain, so the author learns the pattern rather than just applying the patch.

## Steps

1. **Find the scope.** Use the diff the user names; otherwise the uncommitted changes (`git diff` and `git diff --staged`), or the last commit if the tree is clean. Read surrounding code where a finding depends on it.
2. **Check each pillar** against [references/checklist.md](references/checklist.md):
   - **Security**: parameterized queries, input validation, path traversal, shell/template injection, hardcoded secrets, auth and ownership checks (IDOR), unsafe deserialization, XSS/CSRF. Details in [references/security.md](references/security.md).
   - **Correctness & edge cases**: null/empty/negative/huge inputs, unicode, timeouts, retries, error paths.
   - **Robustness**: files, sockets, DB connections and listeners closed; idempotent retries.
   - **Performance**: accidental O(N²), N+1 queries, wrong data structure, loading huge files into memory.
   - **Readability**: naming, single responsibility, comments that explain *why*, host-language idioms.
3. **Verify before reporting.** Only report issues you can point to in the code. Run the project's tests or linter if available and say whether they passed.
4. **Report** in this format, most severe first:

```text
✦ Codex review: <scope>

[Severity] file:line — what is wrong
  Analogy: <one-line real-world comparison of the consequence>
  Fix: <minimal correction>
  Pattern: <the habit that prevents it next time>

Pillars: Security <Pass/Issues> · Correctness <…> · Robustness <…> · Performance <…> · Readability <…>
Verdict: <Production ready | Fix before merge | Needs redesign>
```

Severity: **Critical** (exploitable or data loss), **High** (likely bug), **Medium**, **Suggestion**.

## Rules

- No praise padding and no invented findings; "no issues found" is a valid result.
- Don't rewrite the author's design in the review. Flag design risks and let them decide.
- Apply fixes only if the user asks.
