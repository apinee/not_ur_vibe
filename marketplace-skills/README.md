# Standalone Skills

Self-contained versions of the Not Your Vibe workflows, packaged in the open
[Agent Skills](https://agentskills.io) `SKILL.md` format. Each folder works on its own, with no
links back into this repo, so it can be installed directly or uploaded to a skills marketplace.

| Skill | What it does | Source in this repo |
| :--- | :--- | :--- |
| `learning-first-pair-programmer` | Full learning mode: learner architects, analogies, checkpoints, `.vibewise/` notes, safe reset | `skills/learn`, `skills/reset` |
| `senior-code-review-gate` | Teaching-style senior review of a diff with severity, analogy, fix and pattern | `skills/review` |
| `root-cause-bug-explainer` | Debugging as Root Cause → Failure Analogy → Fix | Principle 3 of `behavior.md` |
| `owasp-security-radar` | Beginner-friendly OWASP Top 10 audit | `docs/SECURITY_GUIDELINES.md` |

## Install

Claude Code (personal):

```sh
cp -r marketplace-skills/<skill-name> ~/.claude/skills/
```

Other agents that read `SKILL.md` folders (Codex, Cursor, Copilot, Gemini CLI, etc.): copy the
folder into that agent's skills directory.

## Package for upload

```sh
python3 scripts/package_skills.py
```

Validates every skill (name, description length, links stay inside the folder, no symlinks) and
writes one zip per skill to `dist/skills/`. Use `--check` to validate without writing.

## Keeping copies in sync

Files under `references/` and `scripts/` are verbatim copies of the canonical framework files.
`tests/test_marketplace_skills.py` fails if they drift; after editing a source file, copy it over again.
