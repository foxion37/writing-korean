---
name: writing-korean-redo
description: Revise a previous Korean writing or polishing result using user feedback. Use when the user asks to redo, make it softer, more direct, less formal, more formal, shorter, warmer, stricter, less AI-like, restore tone, or rework only a sentence, paragraph, category, or section. Preserve already approved facts, commands, paths, URLs, numbers, dates, statuses, and approval state.
---

# Writing Korean Redo

## Overview

Revise the most recent Korean writing result without starting over. Apply only the user's requested adjustment unless the previous result contains an obvious preservation error.

## Workflow

1. Read `../writing-korean/references/rules.md` before revising.
2. Identify the source to revise: the most recent answer, a specified file, or a selected passage.
3. Parse the user's adjustment: tone, length, formality, directness, target paragraph, or specific issue.
4. Preserve approved facts and any text the user did not ask to change.
5. Produce the revised version and briefly name the adjustment made.
6. If the user asks for partial redo, return only the revised part unless they ask for the full text.

## Redo Controls

- "더 짧게": remove repetition and secondary explanation first.
- "더 부드럽게": reduce blunt judgment without weakening facts.
- "더 단호하게": remove hedging without adding certainty beyond evidence.
- "덜 AI스럽게": reduce formulaic connectors, excessive bullets, generic conclusion phrases, and unnatural passive phrasing.
- Do not use `—`. Prefer `:` when a separator is needed, and use `-` only when a dash is truly necessary.
- Use `,` as the default punctuation for lists and separators. Use `·` only to emphasize a list of equal-status nouns.
