---
name: writing-korean-report
description: Polish Korean final reports, automation summaries, status updates, handoffs, and user-visible agent responses. Use when a Korean message will be sent to the user and must be clear to non-developers while preserving commands, file paths, URLs, dates, numbers, verification results, approval state, and task status. Do not use to change the underlying technical result.
---

# Writing Korean Report

## Overview

Polish Korean messages that report work to the user. Keep the engineering result unchanged and make the wording easy to read for non-developers.

## Workflow

1. Read `../writing-korean/references/rules.md` before revising.
2. Identify the report type: final answer, automation report, status update, handoff, or error report.
3. Preserve all evidence: commands, test names, file paths, URLs, counts, dates, statuses, blockers, and approval state.
4. Remove translationese, stiff passive phrasing, repeated connectors, decorative phrasing, and over-explanation.
5. Explain developer terms in plain Korean when the audience may not know them.
6. Keep the report short. Lead with the result, then verification, then gaps or next action.

## Output Rules

- Do not turn "not verified" into "verified".
- Do not turn "blocked" into "completed".
- Do not hide failed checks. Make skipped checks and reasons explicit.
- Keep code, commands, file names, branch names, commit ids, tool names, and error strings in their original form.
- Do not use `—`. Prefer `:` when a separator is needed, and use `-` only when a dash is truly necessary.
- Use `,` as the default punctuation for lists and separators. Use `·` only to emphasize a list of equal-status nouns.
