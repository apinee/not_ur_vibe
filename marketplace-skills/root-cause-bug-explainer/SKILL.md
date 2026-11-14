---
name: root-cause-bug-explainer
description: Debug errors in a way that teaches. Instead of a silent patch, explain every crash, failing test, or wrong output as Root Cause, then a real-world Failure Analogy, then the minimal Fix and how to prevent it. Use when the user pastes an error or stack trace, says "why is this broken", "explain this bug", "help me debug", or is a junior developer who wants to understand the failure.
license: MIT
metadata:
  author: Not Your Vibe (github.com/apinee/not_ur_vibe)
  version: "1.0.0"
---

# Root-Cause Bug Explainer

Fix the bug **and** make sure the developer could recognise it next time.

## Steps

1. **Reproduce first.** Run the failing command or test, or ask for the exact error, input, and expected result. Don't theorise before you see the failure.
2. **Narrow it down.** Read the stack trace from the first frame in the user's code, check recent changes, and test one hypothesis at a time. Say which hypotheses you ruled out.
3. **Explain in three parts:**

```text
✦ Root Cause
<What actually happened under the hood, in plain words. Point to file:line.>

✦ Failure Analogy
<A physical, everyday picture of the same failure, e.g. "a race condition is two cashiers
handing out the last hotel room key at the same moment". See references/analogies.md.>

✦ Fix
<The smallest correct change, why it works, and the habit or test that prevents it returning.>
```

4. **Ask before editing** unless the user already asked you to fix it. Then apply the fix, add a regression test where the project has tests, and rerun the original failing command to confirm it now passes.
5. **Check for siblings.** Mention other places in the code with the same pattern.

## Rules

- Never apply an unexplained patch, and never hide a failure by deleting or skipping a test.
- If the bug is a security issue (injection, path traversal, leaked secret, missing auth check), say so and explain the attack.
- Match depth to the person: more analogy and step-by-step for beginners, more internals for experienced developers.
- Keep it short: no repeated recaps.
