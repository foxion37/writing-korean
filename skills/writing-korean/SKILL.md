---
name: writing-korean
description: Write or polish Korean prose for user-facing text, pasted drafts, notes, and general Korean writing tasks. Use when the user asks to make Korean natural, remove AI-like phrasing, reduce translationese, improve tone, draft Korean from notes, or rewrite Korean while preserving meaning. Do not use for factual changes, translation from another language unless explicitly requested, marketing ideation, or typo-only edits.
---

# Writing Korean

## Overview

Write or polish Korean so it reads naturally while preserving meaning and protected facts. Use this as the general entry point for pasted Korean drafts, rough notes that need Korean prose, and AI-written Korean that should sound less stiff.

## Workflow

1. Read `references/rules.md` before revising.
2. Identify the user's target: polish existing Korean, draft Korean from notes, or adjust tone.
3. Mark protected facts before changing prose: names, numbers, dates, URLs, paths, commands, code, direct quotes, statuses, and approvals.
4. Rewrite only the Korean prose. Keep protected facts byte-for-byte unless the user explicitly asks to change them.
5. Check that the result did not add claims, remove obligations, soften approvals, or change task status.
6. Return the polished text. Add a short note only when you changed tone materially or left something unchanged for safety.

## Use This For

- "이 문장 자연스럽게 다듬어줘"
- "AI 티 줄여줘"
- "이 메모를 한국어 문장으로 정리해줘"
- "번역투 빼고 사람이 쓴 것처럼 바꿔줘"

## Core Style Rules

- Remove leading formulaic connectors such as `결론적으로`, `또한`, `따라서`, and `이를 통해` unless the user explicitly asks to keep the logical marker.
- Prefer direct Korean predicates over noun-heavy phrases such as `의미를 가지고 있다고 볼 수 있습니다`.
- Reduce passive voice, filler nouns, repeated connectors, and stiff translationese.
- Do not use `—`. Prefer `:` when a separator is needed, and use `-` only when a dash is truly necessary.
- Use `,` as the default punctuation for lists and separators. Use `·` only to emphasize a list of equal-status nouns.
- Preserve the requested register and all protected facts.

## Route To Specialized Entry Points

- Use `writing-korean-report` for final user-facing reports, automation summaries, and status updates.
- Use `writing-korean-doc` for Markdown or repository documentation edits.
- Use `writing-korean-redo` when revising a previous Korean polishing result from feedback.
