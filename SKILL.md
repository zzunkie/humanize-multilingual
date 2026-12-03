---
name: humanize-multilingual
description: Detect and rewrite AI writing tells, translationese, and mechanical cadence across 9 languages (en, ko, ja, zh-Hans, zh-Hant, es, de, fr, pt-BR) while preserving facts, numbers, code, links, Markdown front matter, and JSON keys. Use for engineering blogs, product websites, i18n copy, and technical docs.
---

# humanize-multilingual

An agent skill and zero-dependency Python checker for stripping AI-generated tells and English-to-target translationese across 9 languages (`en`, `ko`, `ja`, `zh-Hans`, `zh-Hant`, `es`, `de`, `fr`, `pt-BR`).

## Non-negotiable invariants (all languages)

1. **No invented facts.** Never add numbers, dates, benchmarks, quotes, citations, or claims that are not in the source text. Do not derive new sums, averages, or percentages from source numbers.
2. **Preserve structure and code.** Keep code fences, inline code, `diagram` blocks, Markdown tables, YAML front matter keys (`slug`, `date`, `updated`), JSON keys, format placeholders (`{n}`, `%s`), URLs, and footnote anchors (`[^1]`) intact.
3. **Preserve meaning and modality.** Do not flip negation, tense, conditions, scope qualifiers ("only", "at least"), or certainty ("in review" vs. "shipped").
4. **No decorative em dashes.** Do not insert em dashes (`—`) into prose; recast existing ones with commas, parentheses, or separate sentences.
5. **Respect UI copy length.** When polishing `i18n/*.json` headlines, buttons, or navigation labels, keep length and line breaks compatible with the layout.

## Language routing

Read the rule guide for the language you are editing before rewriting:

| Language | Code | Rule guide |
| --- | --- | --- |
| English | `en` | `rules/en.md` |
| Korean | `ko` | `rules/ko.md` |
| Japanese | `ja` | `rules/ja.md` |
| Simplified Chinese | `zh-Hans` | `rules/zh-Hans.md` |
| Traditional Chinese (Taiwan) | `zh-Hant` | `rules/zh-Hant.md` |
| Spanish | `es` | `rules/es.md` |
| German | `de` | `rules/de.md` |
| French | `fr` | `rules/fr.md` |
| Brazilian Portuguese | `pt-BR` | `rules/pt-BR.md` |

## Workflow

1. **Pre-scan the draft** with the bundled Python checker (or the optional Rust binary `humanize-check`, which shares the exact same `rules/patterns.json`):
   ```bash
   python3 scripts/check_humanize.py scan --lang <code|auto> <path>
   # or, if installed:
   humanize-check scan --lang <code|auto> <path>
   ```
2. **Read the matching `rules/<code>.md` file** and rewrite the prose in the target language so it reads like a native practitioner wrote it directly, not like an English draft translated word for word.
3. **Verify post-edit quality and fidelity** against the original file:
   ```bash
   python3 scripts/check_humanize.py scan --lang <code|auto> <rewritten>
   python3 scripts/check_humanize.py fidelity <original> <rewritten>
   ```
   The fidelity check verifies that numbers, URLs, footnotes, fenced blocks, YAML front matter (`slug`, `date`), and JSON key shapes/placeholders survived the edit. Both `scripts/check_humanize.py` and `humanize-check` accept `--patterns <file>` to load custom rules.
4. **Optional deep Korean checks:** If you also have local Korean checkers installed (`slop-rewrite` or `im-not-ai`), you can run them alongside `scripts/check_humanize.py`.

## Multi-locale batch tips

- Split large sites or multi-language blogs by locale so each worker edits only its assigned language files.
- Keep English titles stable when OG share images or external links depend on them.
- Run your site build or i18n renderer after rewriting and inspect rendered desktop and mobile screens for wrapping or clipping.
