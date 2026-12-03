# humanize-multilingual

**English** | [한국어](docs/i18n/README.ko.md) | [日本語](docs/i18n/README.ja.md) | [简体中文](docs/i18n/README.zh-Hans.md) | [繁體中文](docs/i18n/README.zh-Hant.md) | [Español](docs/i18n/README.es.md) | [Deutsch](docs/i18n/README.de.md) | [Français](docs/i18n/README.fr.md) | [Português (BR)](docs/i18n/README.pt-BR.md)

An agent skill pack with dual **Python (zero-dependency)** and **Rust (single-binary)** checkers for removing AI writing tells and English-to-target translationese across **9 languages**:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Works with **Claude Code**, **Codex**, **Antigravity CLI**, and **Cursor**. Built while editing the 9-language product site and 117 localized blog posts for [Yardlet](https://github.com/zzunkie/yardlet), and refined with native-community AI-tell research across each language.

## How it works

This tool does not blindly find-and-replace words or block writing outright. It runs a three-step review loop:

1. **Pre-scan (`scan`):** The Python or Rust checker reads the file (automatically skipping fenced code blocks and inline code) and flags `warn` (high-confidence AI clichés, English calques, regional leaks) and `info` (context-dependent style cues) with exact line numbers. The checker never mutates files.
2. **Agent rewrite:** Your coding agent reads the matching `rules/<lang>.md` guide alongside the scan report and rewrites the prose so it reads like a native developer wrote it directly.
3. **Post-scan and fidelity check (`scan` + `fidelity`):** Re-running `scan` verifies remaining warnings, and `fidelity <original> <rewritten>` checks that numbers, URLs, footnotes, code blocks, YAML `slug`/`date`, JSON keys, and `{n}` placeholders stayed intact. Both commands exit `1` on violations, so you can also wire them into CI or pre-commit hooks as a quality gate.

## Examples

Every example below preserves the exact same facts, scope, and numbers (`fidelity` PASS) while removing AI clichés and translationese.

### 1. Product copy (stripping AI marketing clichés)

Before:

```text
Yardlet seamlessly bridges the gap between multiple agent CLIs and boasts a
native Mac app that runs them side by side without hooks, wrappers, or settings
changes.
```

After:

```text
Yardlet runs multiple agent CLIs side by side in one native Mac app, with no
hooks, no wrappers, and no settings changes.
```

Why changed: cut inflated marketing idioms (`seamlessly`, `bridges the gap between`, `boasts a`) and led directly with what the app does.

### 2. Technical blog paragraph (modern LLM cadence to practitioner voice)

Before:

```text
At its core, it is worth noting that a high cache hit rate plays a crucial role
in keeping token budgets under control. Yet across 8 days of sessions, the data
quietly became more surprising: 98% of all tokens were cache reads, while cache
reads accounted for only 52% of total cost, confirming that cache misses
dominate the bill. Ultimately, the real driver is the higher write price paid
whenever the cache breaks.
```

What the checker flags:

```text
$ humanize-check scan --lang en draft-blog.md
draft-blog.md:1 [en/EN-02/warn] 'At its core' -> Staged throat-clearing, discourse marker, or boilerplate wrap-up.
draft-blog.md:1 [en/EN-02/warn] 'worth noting that' -> Staged throat-clearing, discourse marker, or boilerplate wrap-up.
draft-blog.md:1 [en/EN-04/warn] 'plays a crucial role in' -> Copula avoidance or significance inflation; state the mechanism directly.
draft-blog.md:3 [en/EN-05/warn] 'quietly became' -> Dramatic staging verb or AI marketing idiom.
draft-blog.md:4 [en/EN-03/info] ', confirming that' -> Participial tail; consider splitting into a direct sentence.
Summary: 4 warn, 1 info across 1 file(s).
```

After rewriting with `rules/en.md` (same 3-sentence arc, same numbers):

```text
You might expect a high cache hit rate to keep token costs low, yet 8 days of
session logs told a different story. Cache reads made up 98% of all tokens, but
only 52% of total cost. Even with a high hit rate, each cache miss triggers a
much more expensive cache write.
```

Why changed: removed staged discourse markers (`At its core`, `worth noting that`, `Ultimately`), dramatic framing (`quietly became`), and the `, confirming that` tail without summarizing away the reasoning or changing any measurement.

Post-edit verification:

```text
$ humanize-check scan --lang en --strict final-blog.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity draft-blog.md final-blog.md
PASS: fidelity invariants preserved.
```

Native before/after examples for the other 8 languages live in each localized README above.

## What is inside

- **`SKILL.md`**: Shared editing invariants (no invented numbers, preserved code fences, Markdown front matter, URLs, footnotes, and JSON keys) plus per-language routing.
- **`rules/patterns.json`**: Single source of truth for **59 cross-engine regex rules** (3 common + 56 language-specific patterns across all 9 locales), shared identically by both Python and Rust.
- **`rules/<lang>.md`**: Original prose and stylistic guides for each of the 9 languages covering high-frequency AI clichés, English calques, regional terminology (`zh-Hant` Taiwan vs. `zh-Hans`, `pt-BR` vs. European Portuguese), and structural habits with before/after examples.
- **`scripts/check_humanize.py`**: Standard-library Python 3 CLI (zero external dependencies) for instant local use.
- **`cli/` (`humanize-check`)**: Fast standalone Rust CLI (`regex`, `serde`, `serde_json` only) that embeds `rules/patterns.json` at compile time and maintains output parity with the Python checker (verified in CI).
- **`install.sh`**: Installs the skill into `~/.agents/skills/humanize-multilingual` and symlinks it into detected agent skill directories (`--uninstall` removes everything cleanly).

## Quick start

### 1. Install the agent skill (works out of the box with Python 3)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Then ask your coding agent to humanize a file or locale folder using the `humanize-multilingual` skill, or invoke the Python checker directly:

```bash
# Scan a file or directory (auto-detects language from path or script)
python3 scripts/check_humanize.py scan path/to/posts/

# Scan a specific locale with JSON output
python3 scripts/check_humanize.py scan --lang ko --json i18n/ko.json

# Verify that an edit kept every invariant intact
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. Optional: install the standalone Rust CLI (`humanize-check`)

If you want a single native binary for CI pipelines, pre-commit hooks, or large multi-locale repositories:

```bash
cargo install --path cli
```

The CLI uses the exact same flags and JSON output schema as the Python script, and embeds `rules/patterns.json` so it runs from any directory (override with `--patterns path/to/custom.json`):

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang ja --strict docs/ja/
humanize-check fidelity original.md rewritten.md
```

## Supported languages

| Language | Code | Localized README | Rule guide | Rules (`patterns.json`) | Key focus |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](README.md) | [rules/en.md](rules/en.md) | 7 | Inflated verbs, copula avoidance, 2025–2026 discourse markers, vague authority, participial tails |
| Korean | `ko` | [한국어](docs/i18n/README.ko.md) | [rules/ko.md](rules/ko.md) | 9 | `~에 있어서` calques, inanimate subjects, double passives, textbook openers, contrast formulas |
| Japanese | `ja` | [日本語](docs/i18n/README.ja.md) | [rules/ja.md](rules/ja.md) | 7 | Hedging endings (`ではないでしょうか`), `静かに無視` calques, `〜することができます`, overused `あなた` |
| Simplified Chinese | `zh-Hans` | [简体中文](docs/i18n/README.zh-Hans.md) | [rules/zh-Hans.md](rules/zh-Hans.md) | 6 | `不是……而是……`, faux-candid openers, buzzwords (`底层逻辑`/`抓手`), `进行+verb`, `在当地` |
| Traditional Chinese (Taiwan) | `zh-Hant` | [繁體中文](docs/i18n/README.zh-Hant.md) | [rules/zh-Hant.md](rules/zh-Hant.md) | 4 | AI fillers plus 29 PRC-to-Taiwan engineering term guards (`代碼`→`程式碼`, `緩存`→`快取`, etc.) |
| Spanish | `es` | [Español](docs/i18n/README.es.md) | [rules/es.md](rules/es.md) | 6 | English calques (`CLIs`, `sumérgete`, `desbloquear potencial`), false dichotomies, trailing gerunds |
| German | `de` | [Deutsch](docs/i18n/README.de.md) | [rules/de.md](rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, macro openers, heavy nominalization |
| French | `fr` | [Français](docs/i18n/README.fr.md) | [rules/fr.md](rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, dissertation padding, binary contrasts |
| Brazilian Portuguese | `pt-BR` | [Português (BR)](docs/i18n/README.pt-BR.md) | [rules/pt-BR.md](rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, PT-PT leaks (`ficheiro`/`utilizador`/`ecrã`), trailing gerunds |

## Testing

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`tests/test_checker.py` runs both the Python unit suite and Python-vs-Rust parity checks whenever `cli/target/debug/humanize-check` is built.

## Credits and License

All rule files, scripts, Rust code, and tests in this repository were written from scratch. See [CREDITS.md](CREDITS.md) for the open-source single-language projects and native-community style discussions that informed this pack.

Released under the [MIT License](LICENSE).
