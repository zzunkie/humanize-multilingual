# humanize-multilingual

An agent skill pack and zero-dependency Python checker for removing AI writing tells and English-to-target translationese across **9 languages**:

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

Works with **Claude Code**, **Codex**, **Antigravity CLI**, and **Cursor**. Built while editing the 9-language product site and 117 localized blog posts for [Yardlet](https://github.com/zzunkie/yardlet).

## What is inside

- **`SKILL.md`**: Shared editing invariants (no invented numbers, preserved code fences, Markdown front matter, URLs, footnotes, and JSON keys) plus per-language routing.
- **`rules/<lang>.md`**: Original, practical rules for each of the 9 languages covering common AI clichés, English calques, regional terminology (`zh-Hant` Taiwan vs. `zh-Hans`, `pt-BR` vs. European Portuguese), and punctuation habits.
- **`scripts/check_humanize.py`**: Standard-library Python 3 CLI that:
  - scans Markdown, JSON (`i18n/*.json`), and text files while ignoring fenced code blocks and inline code,
  - checks edit fidelity (`fidelity <original> <rewritten>`) so rewrites never drop URLs, footnotes, YAML `slug`/`date`, code blocks, JSON keys, or format placeholders, and never sneak new numbers into prose.
- **`install.sh`**: Installs the skill into `~/.agents/skills/humanize-multilingual` and symlinks it into detected agent skill directories (`--uninstall` removes everything cleanly).

## Quick start

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

Then ask your coding agent to humanize a file or locale folder using the `humanize-multilingual` skill, or run the checker directly:

```bash
# Scan a file or directory (auto-detects language from path or script)
python3 scripts/check_humanize.py scan path/to/posts/

# Scan a specific locale with JSON output
python3 scripts/check_humanize.py scan --lang ko --json i18n/ko.json

# Verify that an edit kept every invariant intact
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

## Supported languages

| Language | Code | Rule file | Key focus |
| --- | --- | --- | --- |
| English | `en` | `rules/en.md` | Inflated verbs, staged openers, participial tails, em dashes |
| Korean | `ko` | `rules/ko.md` | Literal English calques, inanimate subjects, double passives, stacked modifiers |
| Japanese | `ja` | `rules/ja.md` | Overused `あなた`, inanimate subjects, `〜することができます`, bold-colon bullets |
| Simplified Chinese | `zh-Hans` | `rules/zh-Hans.md` | Cliché modifiers, `进行+verb` nominalization, `local` mistranslations |
| Traditional Chinese (Taiwan) | `zh-Hant` | `rules/zh-Hant.md` | AI tells plus Taiwan engineering terms (`行程`, `用戶端`, `預設`, `記憶體`) |
| Spanish | `es` | `rules/es.md` | English calques (`soportar`, `asumir`, `CLIs`), trailing gerunds, sentence case |
| German | `de` | `rules/de.md` | `nahtlos`/`darüber hinaus` clichés, heavy nominalization, compound hyphenation |
| French | `fr` | `rules/fr.md` | `de manière transparente`/`force est de constater`, trailing participles, title case |
| Brazilian Portuguese | `pt-BR` | `rules/pt-BR.md` | English calques, Portugal PT leakage, trailing gerunds, em dashes |

## 한국어 요약

9개 언어(`en`, `ko`, `ja`, `zh-Hans`, `zh-Hant`, `es`, `de`, `fr`, `pt-BR`)로 된 제품 홈페이지(`i18n/*.json`), 기술 블로그, 문서를 윤문할 때 언어별 AI 상투어와 영어 직역투를 걷어내는 스킬 팩과 Python 검사기입니다. 숫자·코드·링크·YAML front matter·JSON 키를 깨뜨리지 않는지 `scripts/check_humanize.py fidelity`로 자동 대조할 수 있으며, `./install.sh` 한 번으로 Claude Code·Codex·Antigravity·Cursor에 연결됩니다.

## Testing

```bash
python3 -m unittest discover -s tests -v
```

## Credits and License

All rule files, scripts, and tests in this repository were written from scratch. See [CREDITS.md](CREDITS.md) for the open-source single-language humanizer projects that inspired this 9-language pack.

Released under the [MIT License](LICENSE).
