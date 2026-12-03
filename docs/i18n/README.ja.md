# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

**9言語**にわたるAI特有の定型表現や英語直訳の翻訳調を取り除くエージェントスキルパックです。外部依存なしの **Pythonチェッカー** と単一バイナリの **Rust CLI** の両方を同梱しています。

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

**Claude Code**、**Codex**、**Antigravity CLI**、**Cursor** に対応しています。[Yardlet](https://github.com/zzunkie/yardlet) の9言語製品サイトと117本の多言語ブログ記事を推敲する過程で開発し、各言語圏の開発者コミュニティで議論されているAI文体パターンを取り入れました。

## 仕組み

単語を機械的に一括置換するのではなく、3段階のレビューサイクルで文章を整えます。

1. **事前スキャン (`scan`)**: PythonまたはRustのチェッカーがファイルを読み込み（コードブロックとインラインコードは自動スキップ）、`warn`（確度の高いAI定型表現、英語直訳、地域用語の混入）と `info`（文脈次第で見直す文体ヒント）を行番号付きで出力します。ファイル自体は書き換えません。
2. **エージェントによる書き直し**: コーディングエージェントがスキャン結果と対象言語の [`rules/<lang>.md`](../../rules/ja.md) を照らし合わせ、ネイティブの開発者が最初から書いたような自然な文章へ整えます。
3. **事後スキャンと不変条件チェック (`scan` + `fidelity`)**: 再度 `scan` を実行して残存警告を確認し、`fidelity <原文> <修正後>` で数値、URL、脚注、コードブロック、YAMLの `slug`/`date`、JSONキー、`{n}` プレースホルダーが崩れていないか検証します。違反があれば終了コード `1` を返すため、CIやpre-commitフックの品質ゲートにも組み込めます。

## 推敲例

以下の例はいずれも、事実・範囲・数値をそのまま維持しながら（`fidelity` PASS）、AI特有の定型表現や翻訳調だけを取り除いたものです。

### 1. 製品紹介・UIコピー（英語直訳の翻訳調を解消）

修正前:

```text
あなたのMac上で、フックやラッパーを使わずに複数のエージェントCLIをシームレスに並列実行することができます。
既存の設定ファイルに書き込まずにそのまま動かす機能を提供しています。
```

修正後:

```text
手元のMacで複数のエージェントCLIをそのまま並列実行します。
フックやラッパーは挟まず、既存の設定ファイルにも一切書き込みません。
```

変更理由: 英語直訳の「`あなたの`」、誇張語（`シームレス`）、冗長な述語（`することができます`・`を提供しています`）を削り、動作と制約を2文に整理しました。

### 2. 技術ブログ段落（LLM調の文章を実務者の語り口へ）

修正前 (`draft-blog.md`):

```text
キャッシュヒット率さえ高ければ、トークンコストは自然と抑えられると思われがちではないでしょうか。
しかし8日間のセッションログを集計すると、意外な傾向が浮き彫りになりました。
全トークンの98%がキャッシュ読み込みだったにもかかわらず、コスト全体に占める割合は52%にとどまっています。
結論として、コストを左右するのは単なるヒット率の高さではなく、キャッシュミス時に発生する高額な書き込み単価です。
```

チェッカーの検出結果:

```text
$ humanize-check scan --lang ja draft-blog.md
draft-blog.md:1 [ja/JA-05/warn] 'ではないでしょうか' -> 結論を避けるAI特有の曖昧な文末表現。
draft-blog.md:2 [ja/JA-01/warn] '浮き彫り' -> AI定型語・誇張表現。
draft-blog.md:4 [ja/JA-01/warn] '結論として' -> AI定型語・誇張表現。
draft-blog.md:4 [ja/JA-07/warn] '単なるヒット率の高さではなく' -> 「単なるXではなくY」の定型対比構文; 要点を直接記述。
Summary: 4 warn, 0 info across 1 file(s).
```

[`rules/ja.md`](../../rules/ja.md) に沿って書き直した結果 (`final-blog.md`、同じ3文構成・同じ数値):

```text
キャッシュヒット率が高ければトークンコストも低く抑えられると思いがちですが、8日間のセッションログを集計すると結果は違いました。
全トークンの98%はキャッシュ読み込みだったものの、コスト全体に占める割合は52%にとどまりました。
ヒット率が高くても、キャッシュが外れたときの書き込み単価のほうがはるかに高いためです。
```

変更理由: 曖昧な問いかけ（`ではないでしょうか`）、大げさな動詞（`浮き彫り`）、定型の締め（`結論として`）と対比構文（`単なる〜ではなく`）を除き、数値（`8`・`98%`・`52%`）と論理をそのまま3文にまとめました。

修正後の検証:

```text
$ humanize-check scan --lang ja --strict final-blog.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity draft-blog.md final-blog.md
PASS: fidelity invariants preserved.
```

## 同梱ファイル

- [`SKILL.md`](../../SKILL.md): 共通の編集不変条件（数値の捏造禁止、コードフェンス・Markdownフロントマター・URL・脚注・JSONキーの保持）と言語別ルーティング定義。
- [`rules/patterns.json`](../../rules/patterns.json): PythonとRustで完全共有する **59個の正規表現ルール**（共通3個＋9言語別56個）の単一ソース。
- [`rules/<lang>.md`](../../rules/ja.md): 9言語それぞれの頻出AI表現、英語直訳、地域用語（`zh-Hant` 台湾用語 vs. `zh-Hans`、`pt-BR` vs. 欧州ポルトガル語）、文構造の書き換えガイド。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): 標準ライブラリのみで動作するPython 3 CLI。インストール不要ですぐ使えます。
- `cli/` (`humanize-check`): `rules/patterns.json` をコンパイル時に埋め込む単体Rust CLI（依存は `regex`、`serde`、`serde_json` のみ）。Python版との出力一致をCIで検証しています。
- `install.sh`: `~/.agents/skills/humanize-multilingual` へスキルを配置し、検出した各エージェントのスキルディレクトリにシンボリックリンクを作成します（`--uninstall` で一括削除）。

## クイックスタート

### 1. エージェントスキルのインストール（Python 3でそのまま動作）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

インストール後、コーディングエージェントに `humanize-multilingual` スキルでファイルやロケールフォルダの推敲を依頼するか、Pythonチェッカーを直接実行します。

```bash
# ファイルまたはディレクトリをスキャン（パスと文字種から言語を自動判定）
python3 scripts/check_humanize.py scan path/to/posts/

# 言語を指定してJSON形式で出力
python3 scripts/check_humanize.py scan --lang ja --json i18n/ja.json

# 修正前後で不変条件が保たれているか検証
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. オプション: 単体Rust CLI (`humanize-check`) のインストール

CIパイプライン、pre-commitフック、大規模な多言語リポジトリで高速なネイティブバイナリを使いたい場合にインストールします。

```bash
cargo install --path cli
```

フラグやJSON出力形式はPythonスクリプトと同一です。`rules/patterns.json` をバイナリ内に埋め込んでいるため任意のディレクトリから実行でき、`--patterns path/to/custom.json` で独自ルールへの差し替えにも対応します。

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang ja --strict docs/ja/
humanize-check fidelity original.md rewritten.md
```

## 対応言語

共通ルール3個（`COMMON-01`〜`03`）と言語別ルール56個の計 **59ルール** を [`rules/patterns.json`](../../rules/patterns.json) に収録しています。

| 言語 | コード | 多言語README | ルールガイド | ルール数 | 主な検出対象 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | 誇張動詞、コピュラ回避、談話標識、曖昧な権威付け、分詞構文の末尾 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | `~에 있어서` 直訳、無生物主語、二重受身、教科書調導入、対比テンプレ |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | 曖昧な語尾（`ではないでしょうか`）、`静かに無視` 直訳、`〜することができます`、過剰な `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`、疑似口語導入、バズワード（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台湾） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | AI定型語に加え29語の台湾技術用語ガード（`代碼`→`程式碼`、`緩存`→`快取` など） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | 英語直訳（`CLIs`、`sumérgete`、`desbloquear potencial`）、偽の二項対立、末尾現在分詞 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`、大げさな導入、過剰な名詞化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`、`adresser un problème`、`pierre angulaire`、論文調の前置き、二項対比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`、欧州ポルトガル語混入（`ficheiro`/`utilizador`/`ecrã`）、末尾動名詞 |

## テスト

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`cli/target/debug/humanize-check` をビルドした状態で `tests/test_checker.py` を実行すると、Pythonユニットテストに加えてPython版とRust版の出力一致テストも自動で走ります。

## クレジットとライセンス

このリポジトリのルールファイル、スクリプト、Rust実装、テストはすべて独自に書き起こしています。参考にした単一言語のオープンソースプロジェクトや各言語圏のスタイル議論は [CREDITS.md](../../CREDITS.md) にまとめました。

[MIT License](../../LICENSE) で公開しています。
