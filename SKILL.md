---
name: humanize-multilingual
description: 'Detect and rewrite AI writing tells, translationese, and mechanical cadence across 9 languages (en, ko, ja, zh-Hans, zh-Hant, es, de, fr, pt-BR) and 7 genres (ui, sns, deck, blog, email, report, docs) while preserving facts, numbers, code, links, Markdown front matter, and JSON keys. Use when asked to polish, proofread or remove AI tells from text, including "윤문해줘", "퇴고해줘", "AI 티 없애줘" and "검토만".'
---

# humanize-multilingual

An agent skill and zero-dependency checker for stripping AI-generated tells and English-to-target translationese across a 2-axis matrix: 9 languages (`en`, `ko`, `ja`, `zh-Hans`, `zh-Hant`, `es`, `de`, `fr`, `pt-BR`) × 7 genres (`ui`, `sns`, `deck`, `blog`, `email`, `report`, `docs`).

## Non-negotiable invariants (all languages and genres)

1. **No invented facts.** Never add numbers, dates, benchmarks, quotes, citations, or claims that are not in the source text. Do not derive new sums, averages, or percentages from source numbers.
2. **Preserve structure and code.** Keep code fences, inline code, `diagram` blocks, Markdown tables, YAML front matter keys (`slug`, `date`, `updated`), JSON keys, format placeholders (`{n}`, `%s`), URLs, and footnote anchors (`[^1]`) intact.
3. **Preserve meaning and modality.** Do not flip negation, tense, conditions, scope qualifiers ("only", "at least"), or certainty ("in review" vs. "shipped").
4. **No decorative em dashes.** Do not insert em dashes (`—`) into prose; recast existing ones with commas, parentheses, or separate sentences.
5. **Preserve each genre's purpose.** Rewriting strips AI filler, not the goal of the format. Keep genuine contextual engagement questions in `sns`, concise factual caveats in `deck`, layout-safe labels in `ui`, culturally appropriate courtesy in `email`, decision-first status and owners in `report`, exact commands and defaults in `docs`, and the author's reasoning arc in `blog`.

## Cross-language 2nd-generation AI tells (all 9 languages)

Beyond surface buzzwords, modern LLMs produce five structural tells that pass basic word-level scanners:

1. **Overused physical-action metaphors (all languages, sharpest in non-English targets):** Expressions modeled on `lay the foundation for`, `move the needle`, `double down on`, `rip out`, `carve out`, or `lock in` can work once, but clustering 4+ in one document sounds unmistakably AI-written. In non-English languages, literal translations of these metaphors sound jarring even once; prefer plain domain verbs (`prepare`, `improve`, `replace`, `finalize`, `drop`, `switch`).
2. **Tribunal or audit-report tone (all languages):** Avoid performative analyst jargon (`preliminary assessment indicates`, `warrants further deliberation`, `attributable variance`, `audit-ready posture`) and stiff formalisms inside ordinary work docs. State what was measured and what needs review plainly.
3. **Internal self-caveat memos elevated into headings (all languages):** Do not turn routine scope caveats (`Caveats and Limitations`, `What This Data Does Not Prove`, `Metrics Excluded From This Report`) into prominent slide or section titles just to perform objectivity. Separate verified facts from ongoing experiments plainly in prose or a short footnote.
4. **Macro rhythm and layout cloning (all languages):** Even when every individual sentence passes lint, repeating the same headline cadence across 10+ slides or sections, stacking 4-column big KPI cards on every top row, repeating `01/02` pill badges, or opening every section with "There are N things..." exposes AI generation immediately. Mix noun-phrase titles with short sentences, and vary prose vs. subheadings.
5. **English-to-target verb/metaphor calques (all 8 non-English languages):** Expressions that are normal in English (`reduce friction`, `leverage a workflow`, `hit a ceiling`, `root cause`, `end-to-end`) become obvious translationese when carried literally into Korean, Japanese, Chinese, Spanish, German, French, or Portuguese. Recast into each language's native wording.

## Axis 1: Language routing

Read the rule guide for the target language before rewriting:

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

## Axis 2: Genre routing

Read the matching genre guide alongside the language guide:

| Genre | Flag | Guide | Focus |
| --- | --- | --- | --- |
| Product UI & web copy | `ui` | `genres/ui.md` | Short, direct labels and recovery steps; no stiff honorifics or cheerleader copy |
| Social posts (LinkedIn, X, Threads) | `sns` | `genres/sns.md` | First-person observations with specific, topic-tied conversation questions instead of template CTAs |
| Proposals & slide decks | `deck` | `genres/deck.md` | Conclusion-first headlines and one-line factual caveats instead of defensive hedges |
| Engineering blogs & essays | `blog` | `genres/blog.md` | Concrete measurements and pacing without macro intros or forced wrap-ups |
| Email, chat & support replies | `email` | `genres/email.md` | Action up front with natural courtesy; no stock AI openers or servile closers |
| Work reports, specs & notes | `report` | `genres/report.md` | Verified deltas, blockers, owners, and open decisions without vague evaluative filler |
| Technical docs, READMEs & changelogs | `docs` | `genres/docs.md` | Exact flags, defaults, and behavior with zero marketing adjectives |

## Workflow

1. **Pick both axes (`--lang` and `--genre`) and pre-scan the draft** with the bundled Python checker (or the optional Rust binary `humanize-check`, which shares the exact same `rules/patterns.json`):
   ```bash
   python3 scripts/check_humanize.py scan --lang <code|auto> --genre <genre|all> <path>
   # or, if installed:
   humanize-check scan --lang <code|auto> --genre <genre|all> <path>
   ```
   Using `--genre <genre>` activates all general language rules plus the rules scoped to that genre; `--genre all` (default) runs every rule.
2. **Read both `rules/<lang>.md` and `genres/<genre>.md`**, then rewrite the prose so it reads like a native practitioner wrote it directly for that format while keeping the genre's communicative intent intact.
3. **Verify post-edit quality and fidelity** against the original file:
   ```bash
   python3 scripts/check_humanize.py scan --lang <code|auto> --genre <genre|all> <rewritten>
   python3 scripts/check_humanize.py fidelity <original> <rewritten>
   ```
   The fidelity check verifies that numbers, URLs, footnotes, fenced blocks, YAML front matter (`slug`, `date`), and JSON key shapes/placeholders survived the edit. Both `scripts/check_humanize.py` and `humanize-check` accept `--patterns <file>` to load custom rules.
4. **Apply a personal style when one is installed:** `personal/` is optional and belongs to the person who installed the skill. Use it for text they will publish, send or review.
   - If `personal/<lang>.md` exists, read it after the language and genre guides. It takes precedence over both, but not over the non-negotiable invariants.
   - If `personal/patterns.json` exists, scan again with it. `--patterns` replaces the built-in rules, so run this in addition to step 3:
     ```bash
     python3 scripts/check_humanize.py scan --lang <code|auto> --genre <genre|all> --patterns personal/patterns.json <rewritten>
     ```
   - Passing a scan is not enough. Reread the whole text against the personal guide, and never copy its contents into public output.
5. **Review only ("검토만"):** Report findings with suggested wording and leave the file unchanged.

## Multi-locale batch tips

- Split large sites or multi-language blogs by locale so each worker edits only its assigned language files.
- Keep English titles stable when OG share images or external links depend on them.
- Run your site build or i18n renderer after rewriting and inspect rendered desktop and mobile screens for wrapping or clipping.
