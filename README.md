# humanize-multilingual

**English** | [한국어](docs/i18n/README.ko.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-Hans.md) | [繁體中文](docs/i18n/README.zh-Hant.md) | [Español](docs/i18n/README.es.md) | [Deutsch](docs/i18n/README.de.md) | [Français](docs/i18n/README.fr.md) | [Português (BR)](docs/i18n/README.pt-BR.md)

An agent skill pack with dual **Python (zero-dependency)** and **Rust (single-binary)** checkers for removing AI writing tells and English-to-target translationese across **9 languages** (`en`, `ko`, `ja`, `zh-Hans`, `zh-Hant`, `es`, `de`, `fr`, `pt-BR`) and **7 document genres** (`ui`, `sns`, `deck`, `blog`, `email`, `report`, `docs`).

Works with **Claude Code**, **Codex**, **Antigravity CLI**, and **Cursor**. Built from real-world multilingual editing workflows and native-community AI-tell research across each language.

## How it works

This tool does not blindly find-and-replace words or flatten every text into the same dry tone. It preserves each genre's purpose (for example, keeping genuine contextual questions in social posts and concise factual caveats in slide decks) through a three-step loop:

1. **Pre-scan (`scan`):** The Python or Rust checker reads the file (skipping fenced code blocks and inline code) and flags `warn` (AI clichés, English calques, regional leaks, genre-specific tells) and `info` (context-dependent style cues) with exact line numbers. The checker never mutates files.
2. **Genre-aware agent rewrite:** Your coding agent reads both `rules/<lang>.md` and `genres/<genre>.md` alongside the scan output and rewrites the text so it fits the language and the medium.
3. **Post-scan and fidelity check (`scan` + `fidelity`):** Re-running `scan --lang <code|auto> --genre <genre>` verifies remaining warnings, and `fidelity <original> <rewritten>` checks that numbers, URLs, footnotes, code blocks, YAML `slug`/`date`, JSON keys, and `{n}` placeholders stayed intact. Both commands exit `1` on violations for optional CI or pre-commit gating.

## Examples

Every example below preserves the exact same facts, scope, and numbers (`fidelity` PASS) while adapting the tone to each genre.

### 1. Product UI copy (`--genre ui`)

Before:

```text
Headline: Lightweight, seamlessly integrated, game-changing workspace.
Empty state: No projects exist yet. Create one now to effortlessly unlock new possibilities!
Error: An unexpected error has occurred. Please kindly try again later.
```

After:

```text
Headline: Lightweight, non-intrusive, versatile workspace.
Empty state: No projects yet. Open a folder to start your first task.
Error: Couldn't save your request. Try again in a moment.
```

Why changed: cut marketing clichés (`seamlessly`, `game-changing`, `effortlessly`, `unlock new possibilities`) and bureaucratic error phrasing (`An unexpected error has occurred`, `Please kindly try again`) so each line tells the user what happened or what to click next.

### 2. Social post (`--genre sns` · LinkedIn, X, Threads)

Before:

```text
Let's be honest. 🚀
The real blocker for team productivity isn't workload. It's unnecessary recurring meetings.

At its core, replacing 4 weekly meetings with async docs saved 3 hours per person every week, confirming that clear rules play a crucial role in faster decisions:
✨ Cancel meetings with no written agenda
✨ Record decisions in a 5-line doc
✨ Keep questions inside the doc thread

Work smarter, not harder. What do you think? Drop your thoughts in the comments! 👇
```

What the checker flags:

```text
$ humanize-check scan --lang en --genre sns sns-draft.md
sns-draft.md:1 [en/GENRE-SNS-02/warn] "Let's be honest." -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-draft.md:4 [en/EN-02/warn] 'At its core' -> Staged throat-clearing, discourse marker, or boilerplate wrap-up.
sns-draft.md:4 [en/EN-03/info] ', confirming that' -> Participial tail; consider splitting into a direct sentence.
sns-draft.md:4 [en/EN-04/warn] 'play a crucial role in' -> Copula avoidance or significance inflation; state the mechanism directly.
sns-draft.md:9 [en/GENRE-SNS-01/warn] 'Drop your thoughts in the comments' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
Summary: 4 warn, 1 info across 1 file(s).
```

After rewriting with `rules/en.md` + `genres/sns.md`:

```text
Replacing 4 weekly meetings with short async docs freed 3 hours per person every week.

We kept three simple rules: no written agenda means no meeting, decisions go in a 5-line doc, and follow-up questions stay in the thread.

Cutting those meetings sped up decisions right away. Which recurring meeting did your team drop first?
```

Why changed: cut the theatrical opener (`Let's be honest. 🚀`), emoji-bullet wall, and slogan (`Work smarter, not harder`), and replaced the copy-paste CTA (`Drop your thoughts in the comments!`) with a specific question tied to the post instead of removing reader engagement.

Post-edit verification:

```text
$ humanize-check scan --lang en --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-draft.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. Proposal / slide deck (`--genre deck`)

Before:

```text
Title: API Latency Optimization Initiative: Expected Impact of Edge Caching
Body: During peak hours, 38% of product catalog requests exceed 800 ms. This proposal seamlessly introduces edge caching for the 64% read-only traffic share.
Footnote: Note: Figures reflect a 30-day staging sample and are not guaranteed production numbers. The 2-week rollout timeline is subject to change depending on infrastructure readiness.
```

After:

```text
Title: 38% of peak catalog requests exceed 800 ms. Edge caching covers the 64% read-only share.
Body: Peak catalog traffic slows down checkout pages. Caching read-only product responses at the edge keeps median latency under 120 ms.
Footnote: 30-day staging sample · 2-week standard rollout.
```

Why changed: turned the colon-subtitle into a scannable conclusion, cut `seamlessly`, and compressed defensive safety disclaimers (`not guaranteed production numbers`, `subject to change depending on`) into one factual footnote line.

Native examples across all 3 genres for the other 8 languages live in each localized README above.

## Supported genres (`--genre`)

| Genre | Guide | Purpose preserved | What gets stripped |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](genres/ui.md) | Short labels, clear next action | Literal UI calques, over-polite error prose, cheerleader empty states |
| `sns` | [genres/sns.md](genres/sns.md) | Conversational tone, contextual reply questions | Theatrical openers, emoji-bullet walls, fake contrasts, copy-paste CTAs |
| `deck` | [genres/deck.md](genres/deck.md) | Scannable claims, factual scope notes | Colon-subtitle titles, apologetic disclaimers, padded B2B buzzwords |
| `blog` | [genres/blog.md](genres/blog.md) | Author voice, full argument and measurements | Textbook preambles, inanimate subjects, forced wrap-up paragraphs |
| `email` | [genres/email.md](genres/email.md) | Polite tone, explicit ask and deadline | Stock openers (`I hope this email finds you well`), servile closers |
| `report` | [genres/report.md](genres/report.md) | Conclusion first (BLUF), owners and dates | Vague evaluative filler (`overall positive progress`), passive dodging |
| `docs` | [genres/docs.md](genres/docs.md) | Exact commands, defaults, and constraints | Marketing adjectives (`powerful and intuitive`), motivational intros |

## What is inside

- **`SKILL.md`**: Shared editing invariants plus 9-language × 7-genre routing.
- **`rules/patterns.json`**: Single source of truth for **83 cross-engine regex rules** (11 common including 8 genre-scoped rules + 72 language-specific patterns across all 9 locales), shared identically by Python and Rust.
- **`rules/<lang>.md`** & **`genres/<genre>.md`**: Original prose guides for each language and each document genre.
- **`scripts/check_humanize.py`**: Standard-library Python 3 CLI (zero external dependencies) for instant local use.
- **`cli/` (`humanize-check`)**: Fast standalone Rust CLI (`regex`, `serde`, `serde_json` only) that embeds `rules/patterns.json` at compile time and maintains output parity with Python (verified in CI).
- **`install.sh`**: Installs the skill (`SKILL.md`, `rules/`, `genres/`, `scripts/`) into `~/.agents/skills/humanize-multilingual` and symlinks it into detected agent skill directories (`--uninstall` removes everything cleanly).

## Quick start

### 1. Install the agent skill (works out of the box with Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Run the Python checker directly or ask your coding agent to use `humanize-multilingual`:

```bash
# Scan a file or directory with language and genre filtering
python3 scripts/check_humanize.py scan --lang ko --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# Verify that an edit kept every invariant intact
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optional: install the standalone Rust CLI (`humanize-check`)

```bash
cargo install --path cli
```

The binary supports the exact same flags (`--lang`, `--genre`, `--json`, `--strict`, `--patterns`):

```bash
humanize-check scan --lang ja --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. Optional: add your own style

Put your own writing rules in `~/.agents/skills/humanize-multilingual/personal/`. The skill reads `<lang>.md` (for example `en.md`) after the built-in guides and runs `patterns.json` as a second scan, using the same format as [rules/patterns.json](rules/patterns.json). Reinstalling and `--uninstall` both keep this folder, and Git ignores it.

## Supported languages (`--lang`)

| Language | Code | Localized README | Rule guide | Rules (`patterns.json`) | Key focus |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](README.md) | [rules/en.md](rules/en.md) | 8 | Inflated verbs, copula avoidance, 2025–2026 discourse markers, vague authority, participial tails |
| Korean | `ko` | [한국어](docs/i18n/README.ko.md) | [rules/ko.md](rules/ko.md) | 17 | `~에 있어서` calques, inanimate subjects, double passives, textbook openers, contrast formulas |
| Japanese | `ja` | [日本語](docs/i18n/README.ja.md) | [rules/ja.md](rules/ja.md) | 8 | Hedging endings (`ではないでしょうか`), `静かに無視` calques, `〜することができます`, overused `あなた` |
| Simplified Chinese | `zh-Hans` | [简体中文](docs/i18n/README.zh-Hans.md) | [rules/zh-Hans.md](rules/zh-Hans.md) | 7 | `不是……而是……`, faux-candid openers, buzzwords (`底层逻辑`/`抓手`), `进行+verb`, `在当地` |
| Traditional Chinese (Taiwan) | `zh-Hant` | [繁體中文](docs/i18n/README.zh-Hant.md) | [rules/zh-Hant.md](rules/zh-Hant.md) | 5 | AI fillers plus 29 PRC-to-Taiwan engineering term guards (`代碼`→`程式碼`, `緩存`→`快取`, etc.) |
| Spanish | `es` | [Español](docs/i18n/README.es.md) | [rules/es.md](rules/es.md) | 7 | English calques (`APIs`, `sumérgete`, `desbloquear potencial`), false dichotomies, trailing gerunds |
| German | `de` | [Deutsch](docs/i18n/README.de.md) | [rules/de.md](rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, macro openers, heavy nominalization |
| French | `fr` | [Français](docs/i18n/README.fr.md) | [rules/fr.md](rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, dissertation padding, binary contrasts |
| Brazilian Portuguese | `pt-BR` | [Português (BR)](docs/i18n/README.pt-BR.md) | [rules/pt-BR.md](rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, PT-PT leaks (`ficheiro`/`utilizador`/`ecrã`), trailing gerunds |

## Testing

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` runs both the Python unit suite and Python-vs-Rust parity checks (including all `--genre` filters) whenever `cli/target/debug/humanize-check` is built.

## Credits and License

All rule files, genre guides, scripts, Rust code, and tests in this repository were written from scratch. See [CREDITS.md](CREDITS.md) for the open-source single-language projects and native-community style discussions that informed this pack.

Released under the [MIT License](LICENSE).
