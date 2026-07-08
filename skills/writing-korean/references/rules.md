# Writing Korean Rules

Load this file before using any `writing-korean*` entry-point skill.

## Non-Negotiables

1. Preserve meaning, factual claims, scope, approvals, status, and verification state.
2. Preserve protected facts byte-for-byte: code, commands, paths, URLs, env vars, identifiers, branch names, commit ids, dates, times, numbers, units, names, product names, model names, error strings, direct quotes, legal clauses, and API fields.
3. Do not add facts, promises, causes, or confidence that the source did not contain.
4. Do not hide blockers, skipped checks, failed tests, or uncertainty.
5. Do not use emojis, decorative punctuation, or promotional phrasing unless the user explicitly asks.

## Korean Style Rules

- Prefer direct Korean predicates over noun-heavy or translated structures.
- Reduce unnecessary passive voice, especially `~되어진다`, `~에 의해`, and `~될 수 있다` when the actor or action is clear.
- Delete or replace formulaic opening connectors such as `결론적으로`, `또한`, `따라서`, and `이를 통해` unless they carry a necessary logical relation. In single-sentence polishing, a leading `결론적으로` is usually filler and should be removed.
- Remove filler nouns such as `것`, `점`, `부분`, and `측면` when they only delay the predicate.
- Keep terms consistent. Do not alternate synonyms for the same concept unless the source already does.
- Keep the user's requested register: formal, plain, warm, direct, or report-like.
- Prefer short paragraphs for reports and instructions. Preserve document structure for documentation edits.

## Punctuation Rules

- Do not use `—`. Prefer `:` when a separator is needed, and use `-` only when a dash is truly necessary.
- Use `,` as the default punctuation for lists and separators. Use the middle dot `·` only to emphasize a list of equal-status nouns.

## Self-Check

Before returning or writing the result, check:

- Did any protected fact change?
- Did the result add or remove a claim?
- Did the result change approval, completion, blocker, or verification state?
- Did the style become too promotional, too literary, or too casual for the context?
- Did any Korean sentence still sound like a direct translation when a natural Korean structure is available?
- Did the result avoid `—` and reserve `·` for emphasized equal-status noun lists?

## Examples

- `결론적으로, 본 작업은 여러 가지 측면에서 중요한 의미를 가지고 있다고 볼 수 있습니다.`
  -> `이 작업은 여러 측면에서 의미가 있습니다.`
- `AI 기술을 통해 효율을 높일 수 있다.`
  -> `AI로 효율을 높일 수 있다.`
