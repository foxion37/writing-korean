---
name: writing-korean-doc
description: Polish Korean documentation in Markdown or repository docs while preserving structure and technical literals. Use when editing Korean prose in README, CONTEXT, PLAN, STATUS, handoff, ADR, policy, guide, or other docs. Preserve frontmatter, headings, tables, code fences, commands, paths, links, identifiers, dates, numbers, and approval/status semantics.
---

# Writing Korean Doc

## Overview

Polish Korean documentation without changing the document's technical meaning or Markdown structure. Use this when editing files rather than only returning a rewritten paragraph in chat.

## Workflow

1. Read `../writing-korean/references/rules.md` before revising.
2. Inspect the target file before editing. Preserve existing conventions, section order, and terminology.
3. Protect frontmatter, headings, links, tables, code fences, inline code, commands, paths, issue ids, branch names, dates, numbers, and quoted source text.
4. Rewrite only Korean prose that benefits from polishing.
5. Keep parallel Korean companion docs semantically aligned when the target repo uses `_KR.md` companion files.
6. Run `git diff --check` after editing.

## Markdown Rules

- Do not rewrap tables unless needed.
- Do not edit code blocks unless the user explicitly asks.
- Do not translate identifiers or product names.
- Do not make docs more promotional unless the document is already marketing copy.
- Do not use `—`. Prefer `:` when a separator is needed, and use `-` only when a dash is truly necessary.
- Use `,` as the default punctuation for lists and separators. Use `·` only to emphasize a list of equal-status nouns.
