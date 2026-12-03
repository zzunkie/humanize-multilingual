# humanize-multilingual

An agent skill pack with dual **Python (zero-dependency)** and **Rust (single-binary)** checkers for removing AI writing tells and English-to-target translationese across **9 languages**:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Works with **Claude Code**, **Codex**, **Antigravity CLI**, and **Cursor**. Built while editing the 9-language product site and 117 localized blog posts for [Yardlet](https://github.com/zzunkie/yardlet), and refined with native-community AI-tell research across each language.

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

| Language | Code | Rule guide | Automated rules (`patterns.json`) | Key focus |
| --- | --- | --- | --- | --- |
| English | `en` | `rules/en.md` | 7 | Inflated verbs, copula avoidance, 2025–2026 discourse markers, vague authority, participial tails |
| Korean | `ko` | `rules/ko.md` | 9 | `~에 있어서` calques, inanimate subjects, double passives, textbook openers, contrast formulas |
| Japanese | `ja` | `rules/ja.md` | 7 | Hedging endings (`ではないでしょうか`), `静かに無視` calques, `〜することができます`, overused `あなた` |
| Simplified Chinese | `zh-Hans` | `rules/zh-Hans.md` | 6 | `不是……而是……`, faux-candid openers, buzzwords (`底层逻辑`/`抓手`), `进行+verb`, `在当地` |
| Traditional Chinese (Taiwan) | `zh-Hant` | `rules/zh-Hant.md` | 4 | AI fillers plus 29 PRC-to-Taiwan engineering term guards (`代碼`→`程式碼`, `緩存`→`快取`, etc.) |
| Spanish | `es` | `rules/es.md` | 6 | English calques (`CLIs`, `sumérgete`, `desbloquear potencial`), false dichotomies, trailing gerunds |
| German | `de` | `rules/de.md` | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, macro openers, heavy nominalization |
| French | `fr` | `rules/fr.md` | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, dissertation padding, binary contrasts |
| Brazilian Portuguese | `pt-BR` | `rules/pt-BR.md` | 6 | `divisor de águas`/`mergulhar`, PT-PT leaks (`ficheiro`/`utilizador`/`ecrã`), trailing gerunds |

## 한국어 요약

9개 언어(`en`, `ko`, `ja`, `zh-Hans`, `zh-Hant`, `es`, `de`, `fr`, `pt-BR`)로 된 제품 홈페이지(`i18n/*.json`), 기술 블로그, 문서를 윤문할 때 언어별 AI 상투어와 영어 직역투를 걷어내는 스킬 팩과 검사기입니다.

- 59개 공통·언어별 규칙을 `rules/patterns.json` 한 곳에 두고, **Python(표준 라이브러리, 기본)**과 **Rust 단일 바이너리(`cli/humanize-check`, 선택 설치)**가 똑같은 규칙과 출력 형식을 공유합니다.
- 숫자·URL·각주·코드 블록·YAML `slug`/`date`·JSON 키·플레이스홀더 보존 여부를 `fidelity` 명령으로 자동 검증합니다.
- `./install.sh` 한 번으로 Claude Code·Codex·Antigravity·Cursor에 연결됩니다.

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
