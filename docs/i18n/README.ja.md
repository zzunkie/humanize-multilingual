# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

**9言語 × 7ジャンル**にわたるAI特有の定型表現や英語直訳の翻訳調を取り除くエージェントスキルパックです。外部依存なしの **Pythonチェッカー** と単一バイナリの **Rust CLI** の両方を同梱しています。

- **9言語**: `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7ジャンル**: `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

**Claude Code**、**Codex**、**Antigravity CLI**、**Cursor** に対応しています。実務での多言語サイト・技術ドキュメント推敲の知見と、各言語圏コミュニティで議論されているAI文体パターンをもとに整理しました。

## 仕組み

単語を機械的に一括置換したり、すべての文章を一律に無機質なトーンへ削ったりはしません。**各ジャンルの目的を残したままAI特有のクセだけを取り除く**設計です。たとえばSNS投稿（`sns`）では読者とのやり取り自体を消すのではなく、テンプレ的なコメント誘導を本文の文脈に沿った具体的な問いかけに置き換えます。提案書・スライド（`deck`）では言い訳じみた免責文を簡潔な事実の注記1行へ整えます。

3段階のループで文章を整えます。

1. **事前スキャン (`scan`)**: PythonまたはRustのチェッカーがファイルを読み込み（コードブロックとインラインコードは自動スキップ）、`warn`（確度の高いAI定型表現、英語直訳、地域用語の混入、ジャンル固有の定型句）と `info`（文脈次第で見直す文体ヒント）を行番号付きで出力します。ファイル自体は書き換えません。
2. **ジャンル対応のエージェント書き直し**: コーディングエージェントがスキャン結果とあわせて、対象言語の [`rules/<lang>.md`](../../rules/ja.md) と対象ジャンルの [`genres/<genre>.md`](../../genres/ui.md) を参照し、言語と媒体に合う自然な文章へ書き直します。
3. **事後スキャンと不変条件チェック (`scan` + `fidelity`)**: `scan --lang <code|auto> --genre <genre>` を再実行して残存警告を確認し、`fidelity <原文> <修正後>` で数値、URL、脚注、コードブロック、YAMLの `slug`/`date`、JSONキー、`{n}` プレースホルダーが崩れていないか検証します。違反があれば終了コード `1` を返すため、CIやpre-commitフックの品質ゲートにも組み込めます。

## 推敲例

以下の例はいずれも、事実・範囲・数値をそのまま維持しながら（`fidelity` PASS）、各ジャンルの目的に合わせてトーンを整えたものです。

### 1. 製品UIコピー (`--genre ui`)

修正前:

```text
見出し: あなたの開発環境をシームレスに統合する、画期的なワークスペース。
空の状態: プロジェクトがまだ存在しません。今すぐ新しいプロジェクトを作成して、効率的なワークフローを活用してみてはいかがでしょうか！
エラー: 予期しないエラーが発生いたしました。恐れ入りますが、しばらくしてからもう一度お試しください。
```

修正後:

```text
見出し: 軽く、設定を変えずに複数プロジェクトを並べられるワークスペース。
空の状態: プロジェクトはまだありません。フォルダを開いて最初の作業を始めましょう。
エラー: リクエストを保存できませんでした。少し待ってからもう一度試してください。
```

変更理由: 英語直訳の「`あなたの`」や誇張語（`シームレス`、`画期的な`）、曖昧な勧め文句（`を活用してみては`）、過剰に堅苦しいエラー文（`予期しないエラーが発生いたしました`）を削り、起きた事象と次の操作をすぐ分かる形に整えました。

### 2. SNS投稿 (`--genre sns` · LinkedIn, X, Threads)

修正前 (`sns-draft.md`):

```text
正直に言います。🚀
チームの生産性を下げているのは、単なる業務量ではなく無駄な定例会議です。

結論として、週4回の定例会議を非同期ドキュメントに切り替えたことで、1人あたり週3時間の削減を実現することができます。明確なルールが不可欠と言えるでしょう。
✨ アジェンダのない会議はすぐ中止する
✨ 決定事項は5行のドキュメントにまとめる
✨ 追加の質問はドキュメントのスレッドで完結させる

ツールより仕組みが大事です。あなたのチームではどうですか？コメントで教えてください！👇
```

チェッカーの検出結果:

```text
$ humanize-check scan --lang ja --genre sns sns-draft.md
sns-draft.md:1 [ja/GENRE-SNS-02/warn] '正直に言います' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-draft.md:2 [ja/JA-07/warn] '単なる業務量ではなく' -> 「単なるXではなくY」の定型対比構文; 要点を直接記述。
sns-draft.md:4 [ja/JA-01/warn] '結論として' -> AI定型語・誇張表現。
sns-draft.md:4 [ja/JA-01/warn] '不可欠' -> AI定型語・誇張表現。
sns-draft.md:4 [ja/JA-01/warn] 'と言えるでしょう' -> AI定型語・誇張表現。
sns-draft.md:4 [ja/JA-02/warn] 'することができます' -> 冗長な翻訳調述語。
sns-draft.md:9 [ja/GENRE-SNS-01/warn] 'コメントで教えてください' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
sns-draft.md:9 [ja/JA-03/info] 'あなたの' -> 英語直訳の「あなたの」; 文脈上不要なら省略または言い換えを検討。
Summary: 7 warn, 1 info across 1 file(s).
```

[`rules/ja.md`](../../rules/ja.md) と [`genres/sns.md`](../../genres/sns.md) に沿って書き直した結果 (`sns-final.md`):

```text
週4回の定例会議を短い非同期ドキュメントに置き換えたら、1人あたり週3時間が空きました。

ルールは三つだけです。アジェンダがない会議は開かない、決定事項は5行のドキュメントに書く、追加の質問はそのスレッドで済ませる。

会議を減らしたことで意思決定もすぐ速くなりました。定例会議を見直すとき、どの会議から削りましたか？
```

変更理由: 芝居がかった導入（`正直に言います。🚀`）、絵文字箇条書き、定型対比やAI語尾（`単なる〜ではなく`、`結論として`、`と言えるでしょう`）を除き、読者との対話を消す代わりにテンプレ誘導（`コメントで教えてください！`）を投稿内容に即した具体的な質問へ置き換えました。

修正後の検証:

```text
$ humanize-check scan --lang ja --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-draft.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. 提案書・スライド (`--genre deck`)

修正前:

```text
タイトル: APIレスポンス遅延改善提案: エッジキャッシュ導入の期待効果
本文: ピーク時間帯の商品一覧リクエストの38%が800msを超えています。本提案では読み取り専用トラフィックの64%にエッジキャッシュをシームレスに導入し、応答速度を高める仕組みを提供しています。
脚注: 注記: 数値は30日間のステージング標本に基づく試算であり、本番保証値ではありません。2週間の展開期間はインフラ準備状況により変動する可能性があります。
```

修正後:

```text
タイトル: ピーク時の商品一覧リクエスト38%が800ms超。エッジキャッシュで読み取り専用64%をカバーします。
本文: ピーク時の商品一覧の遅延は購入画面の体感速度にも響きます。読み取り専用の応答をエッジでキャッシュすれば、中央値を120ms以下に抑えられます。
脚注: 30日間のステージング標本 · 標準展開2週間。
```

変更理由: コロン区切りの副題をひと目で伝わる結論見出しに変え、誇張表現（`シームレス`、`を提供しています`）と防御的な免責文（`本番保証値ではありません`、`変動する可能性があります`）を事実ベースの短い脚注1行へ整理しました。

他8言語の3ジャンル別ネイティブ推敲例は、先頭の言語リンクにある各多言語READMEに収録しています。

## 対応ジャンル (`--genre`)

| ジャンル | ガイド | 残す目的 | 取り除くAI表現 |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | 短いラベル、明確な次の操作 | 直訳UI表現、過剰に堅いエラー文、応援調の空状態コピー |
| `sns` | [genres/sns.md](../../genres/sns.md) | 会話的な語り口、文脈に沿った問いかけ | 芝居がかった導入、絵文字箇条書き、定型対比、テンプレコメント誘導 |
| `deck` | [genres/deck.md](../../genres/deck.md) | ひと目で伝わる主張、事実ベースの前提注記 | コロン副題タイトル、言い訳調の免責文、空疎なB2Bバズワード |
| `blog` | [genres/blog.md](../../genres/blog.md) | 書き手の視点、筋道と実測値 | 教科書調の前置き、無生物主語、無理やりなまとめ段落 |
| `email` | [genres/email.md](../../genres/email.md) | 丁寧なトーン、明確な依頼内容と期限 | 定型冒頭挨拶、過度にへりくだった結び文句 |
| `report` | [genres/report.md](../../genres/report.md) | 結論ファースト（BLUF）、担当者と期日 | 曖昧な評価表現（`全体的に良好な成果`）、受動態の責任回避 |
| `docs` | [genres/docs.md](../../genres/docs.md) | 正確なコマンド、デフォルト値、制約条件 | 宣伝調の形容詞（`強力で直感的な`）、動機づけの前置き |

## 同梱ファイル

- [`SKILL.md`](../../SKILL.md): 共通の編集不変条件（数値の捏造禁止、コードフェンス・Markdownフロントマター・URL・脚注・JSONキーの保持）と9言語 × 7ジャンルルーティング定義。
- [`rules/patterns.json`](../../rules/patterns.json): PythonとRustで完全共有する **83個の正規表現ルール**（ジャンル別8個を含む共通11個＋9言語別72個）の単一ソース。
- [`rules/<lang>.md`](../../rules/ja.md) & [`genres/<genre>.md`](../../genres/ui.md): 各言語・各文書ジャンルごとの書き換えガイド。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): 標準ライブラリのみで動作するPython 3 CLI。インストール不要ですぐ使えます。
- `cli/` (`humanize-check`): `rules/patterns.json` をコンパイル時に埋め込む単体Rust CLI（依存は `regex`、`serde`、`serde_json` のみ）。Python版との出力一致をCIで検証しています。
- `install.sh`: `~/.agents/skills/humanize-multilingual` へスキル（`SKILL.md`、`rules/`、`genres/`、`scripts/`）を配置し、検出した各エージェントのスキルディレクトリにシンボリックリンクを作成します（`--uninstall` で一括削除）。

## クイックスタート

### 1. エージェントスキルのインストール（Python 3でそのまま動作）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

インストール後、コーディングエージェントに `humanize-multilingual` スキルでファイルやロケールフォルダの推敲を依頼するか、Pythonチェッカーを直接実行します。

```bash
# 言語とジャンルを指定してファイルまたはディレクトリをスキャン
python3 scripts/check_humanize.py scan --lang ja --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# 修正前後で不変条件が保たれているか検証
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. オプション: 単体Rust CLI (`humanize-check`) のインストール

```bash
cargo install --path cli
```

Pythonスクリプトと同一のフラグ（`--lang`、`--genre`、`--json`、`--strict`、`--patterns`）に対応しています。

```bash
humanize-check scan --lang ja --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. オプション: 自分の文体を追加

`~/.agents/skills/humanize-multilingual/personal/` に自分の文体ルールを置きます。スキルは標準ガイドの後に `<言語コード>.md`（例: `ja.md`）を読み、`patterns.json` で再度スキャンします。形式は [`rules/patterns.json`](../../rules/patterns.json) と同じです。再インストールや `--uninstall` を実行してもこのフォルダは残り、Gitの対象にもなりません。

## 対応言語 (`--lang`)

共通ルール11個（基本3個＋ジャンル別8個）と言語別ルール72個の計 **83ルール** を [`rules/patterns.json`](../../rules/patterns.json) に収録しています。

| 言語 | コード | 多言語README | ルールガイド | ルール数 | 主な検出対象 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | 誇張動詞、コピュラ回避、談話標識、曖昧な権威付け、分詞構文の末尾 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | `~에 있어서` 直訳、無生物主語、二重受身、教科書調導入、対比テンプレ |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | 曖昧な語尾（`ではないでしょうか`）、`静かに無視` 直訳、`〜することができます`、過剰な `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`、疑似口語導入、バズワード（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台湾） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | AI定型語に加え29語の台湾技術用語ガード（`代碼`→`程式碼`、`緩存`→`快取` など） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | 英語直訳（`APIs`、`sumérgete`、`desbloquear potencial`）、偽の二項対立、末尾現在分詞 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`、大げさな導入、過剰な名詞化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`、`adresser un problème`、`pierre angulaire`、論文調の前置き、二項対比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`、欧州ポルトガル語混入（`ficheiro`/`utilizador`/`ecrã`）、末尾動名詞 |

## テスト

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`cli/target/debug/humanize-check` をビルドした状態で `tests/test_checker.py` を実行すると、Pythonユニットテストに加えてすべての `--genre` フィルタを含むPython版とRust版の出力一致テストが自動で走ります。

## クレジットとライセンス

このリポジトリのルールファイル、ジャンルガイド、スクリプト、Rust実装、テストはすべて独自に書き起こしています。参考にした単一言語のオープンソースプロジェクトや各言語圏のスタイル議論は [CREDITS.md](../../CREDITS.md) にまとめました。

[MIT License](../../LICENSE) で公開しています。
