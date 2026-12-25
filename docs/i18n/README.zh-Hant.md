# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | **繁體中文** | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

支援 **9 種語言 × 7 種文體**的代理程式技能套件，同時內附零相依的 **Python 檢查器**與單一執行檔 **Rust CLI**，用來移除 AI 寫作腔與英文直譯翻譯腔，並在繁體中文環境中把關台灣慣用技術詞彙。

- **9 種語言**：`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 種文體**：`ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

適用於 **Claude Code**、**Codex**、**Antigravity CLI** 與 **Cursor**。這套規則整理自多語系網站與技術文件的日常潤飾流程，並納入各語系社群對 AI 文風的研究整理。

## 運作方式

這套工具不會盲目批次取代詞彙，也不會把每篇文章都磨成一樣乾澀的語氣，而是遵循**「保留各文體的目的，只拿掉 AI 痕跡」**的原則。舉例來說，社群貼文（`sns`）不會直接刪掉讀者互動，而是把複製貼上式的留言套話改成貼近文章脈絡的具體提問；簡報與提案（`deck`）則會把防禦性的免責套話收斂成一行簡潔的事實註記。

整體以三步驟迴圈完成檢查與潤飾：

1. **前置掃描 (`scan`)**：Python 或 Rust 檢查器會讀取檔案（自動略過程式碼區塊與行內程式碼），以精確行號標出 `warn`（高確信度 AI 套詞、英文直譯、中國大陸慣用語混入、文體專屬套話）與 `info`（需視語境判斷的風格提示）。檢查器絕不改寫原始檔案。
2. **文體感知代理程式改寫**：寫程式代理程式會結合掃描報告，同時讀取對應語言的 [`rules/<lang>.md`](../../rules/zh-Hant.md) 與對應文體的 [`genres/<genre>.md`](../../genres/ui.md) 指南，將段落改寫成符合台灣閱讀習慣與媒介特性的自然文字。
3. **複掃與保真驗證 (`scan` + `fidelity`)**：再次執行 `scan --lang <code|auto> --genre <genre>` 確認告警歸零，並用 `fidelity <原文> <改寫後>` 檢查數字、URL、註腳、程式碼區塊、YAML `slug`/`date`、JSON 鍵名與 `{n}` 預留位置是否完好。兩支指令在偵測到違規時都會回傳結束碼 `1`，可直接接進 CI 或 pre-commit 掛鉤當作把關門檻。

## 改寫範例

以下範例都會完整保留原本的事實、範圍與數字（`fidelity` PASS），只依各文體需求移除 AI 套詞、翻譯腔與非台灣慣用詞彙。

### 1. 產品介面文案 (`--genre ui`)

修改前：

```text
標題：輕量、無縫賦能的極致客戶端工作區。
空狀態：目前尚無專案。立即建立專案，一鍵解鎖全新體驗！
錯誤訊息：發生了非預期的錯誤，請稍後再試。
```

修改後：

```text
標題：輕量、不改動原本設定的多專案用戶端工作區。
空狀態：還沒有任何專案。開啟資料夾就能開始第一項工作。
錯誤訊息：無法儲存請求，請稍後再試。
```

改寫原因：刪去空泛行銷詞（`無縫`、`賦能`、`極致`、`一鍵解鎖全新體驗`）與制式錯誤提示（`發生了非預期的錯誤`），並把中國大陸用語（`客戶端`）改為台灣慣用詞（`用戶端`），直接交代現況與下一步動作。

### 2. 社群貼文 (`--genre sns` · LinkedIn, X, Threads)

修改前 (`sns-draft.md`)：

```text
老實說，🚀
拖慢團隊效率的不是工作量，而是多餘的例會。

總而言之，把每週 4 場例會改成異步文件後，每人每週省下 3 小時，清楚的規則對加快決策至關重要：
✨ 沒有書面議程的會議直接取消
✨ 結論寫成 5 行文件留存
✨ 補充討論都在文件討論串完成

這意味著真正的關鍵在於制度。小夥伴們怎麼看？歡迎在留言區分享！👇
```

檢查器輸出：

```text
$ humanize-check scan --lang zh-Hant --genre sns sns-draft.md
sns-draft.md:1 [zh-Hant/GENRE-SNS-02/warn] '老實說，' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-draft.md:2 [zh-Hant/ZHT-04/warn] '不是工作量，而是' -> AI 演講式對比套話或中國行銷用語。
sns-draft.md:4 [zh-Hant/ZHT-01/warn] '總而言之' -> 常見 AI 套詞、誇飾成語或空泛轉折。
sns-draft.md:4 [zh-Hant/ZHT-01/warn] '至關重要' -> 常見 AI 套詞、誇飾成語或空泛轉折。
sns-draft.md:4 [zh-Hant/ZHT-02/warn] '異步' -> 混入中國大陸技術慣用語；請改為台灣常用詞（行程、用戶端、程式碼、快取、執行緒、變數、非同步、資料庫、欄位、介面、呼叫、登入等）。
sns-draft.md:9 [zh-Hant/GENRE-SNS-01/warn] '歡迎在留言區分享' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
sns-draft.md:9 [zh-Hant/ZHT-01/warn] '這意味著' -> 常見 AI 套詞、誇飾成語或空泛轉折。
sns-draft.md:9 [zh-Hant/ZHT-04/warn] '小夥伴們' -> AI 演講式對比套話或中國行銷用語。
Summary: 8 warn, 0 info across 1 file(s).
```

依照 [`rules/zh-Hant.md`](../../rules/zh-Hant.md) 與 [`genres/sns.md`](../../genres/sns.md) 改寫後 (`sns-final.md`)：

```text
把每週 4 場例會改成簡短的非同步文件後，每人每週省下了 3 小時。

我們只留下三條規則：沒有書面議程就不開會、結論寫成 5 行文件、後續問題留在討論串裡處理。

停掉這些例會後，決策速度馬上變快。你們團隊精簡例會時，最先砍掉的是哪一種會？
```

改寫原因：移除做作開場（`老實說，🚀`）、emoji 條列牆、演講式對比（`不是……而是……`）與中國大陸用語（`異步`→`非同步`、`小夥伴們`），並保留社群貼文的互動目的，把制式留言誘導（`歡迎在留言區分享！`）改寫成緊扣主題的具體問題。

改寫後驗證：

```text
$ humanize-check scan --lang zh-Hant --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-draft.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. 提案 / 簡報 (`--genre deck`)

修改前：

```text
標題：API 回應延遲最佳化提案：邊緣快取導入預期效益
內文：尖峰時段有 38% 的商品目錄請求超過 800 ms。本方案無縫對 64% 的唯讀流量進行邊緣快取處理，為效能最佳化打造抓手。
註腳：備註：數字為 30 天預發環境樣本推估，僅供參考，不構成承諾。2 週上線時程將視基礎設施準備情況調整。
```

修改後：

```text
標題：尖峰時段 38% 的商品目錄請求超過 800 ms，邊緣快取可涵蓋其中 64% 的唯讀流量。
內文：尖峰期目錄查詢變慢會拖累結帳頁面速度。將唯讀商品回應快取到邊緣節點後，中位延遲可壓在 120 ms 以內。
註腳：30 天預發環境樣本 · 標準上線期程 2 週。
```

改寫原因：將冒號副標題改為一眼能讀懂的結論句，刪去空洞修飾與名詞化動詞（`無縫`、`抓手`、`進行邊緣快取處理`），並把防禦性免責宣告（`僅供參考，不構成承諾`）精簡成一行事實註腳。

其餘 8 種語言的 3 類文體母語範例可於頁首的各在地化 README 檢視。

## 支援文體 (`--genre`)

| 文體 | 指南 | 保留的目的 | 移除的 AI 痕跡 |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | 簡短標籤、明確的下一步動作 | 英文直譯介面詞彙、制式錯誤提示、喊口號式空狀態文案 |
| `sns` | [genres/sns.md](../../genres/sns.md) | 對話感節奏、緊扣脈絡的互動提問 | 做作開場白、emoji 條列牆、假二元對比、制式留言誘導 CTA |
| `deck` | [genres/deck.md](../../genres/deck.md) | 一眼掃讀的結論、簡潔的事實口徑註記 | 冒號副標題、防禦性免責套話、空泛 B2B 流行語 |
| `blog` | [genres/blog.md](../../genres/blog.md) | 作者第一人稱視角、完整論證與實測數字 | 教科書式宏大開場、無生物主詞、硬湊總結段落 |
| `email` | [genres/email.md](../../genres/email.md) | 得體語氣、清楚的請求事項與期限 | 套話問候開頭、過度卑微的收尾客套 |
| `report` | [genres/report.md](../../genres/report.md) | 結論優先（BLUF）、負責人與時程 | 模糊評價（`整體呈現正向發展`）、被動語態迴避責任 |
| `docs` | [genres/docs.md](../../genres/docs.md) | 精確指令、預設值與限制條件 | 行銷形容詞（`強大且直覺`）、勵志式前言 |

## 套件內容

- [`SKILL.md`](../../SKILL.md)：共用編修不變條件（不憑空新增數據，完整保留程式碼圍欄、Markdown front matter、URL、註腳與 JSON 鍵名）以及 9 語系 × 7 文體路由規則。
- [`rules/patterns.json`](../../rules/patterns.json)：Python 與 Rust 共用的 **83 條正規表達式規則**單一來源（11 條共通規則，含 8 條文體專屬規則 + 72 條語言專屬規則）。
- [`rules/<lang>.md`](../../rules/zh-Hant.md) 與 [`genres/<genre>.md`](../../genres/ui.md)：各語言與各文件文體的原創潤飾指南。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py)：僅使用 Python 3 標準函式庫的本機 CLI，無須額外安裝套件即可執行。
- `cli/` (`humanize-check`)：獨立 Rust CLI（僅相依 `regex`、`serde`、`serde_json`），編譯時直接內嵌 `rules/patterns.json`，並在 CI 中驗證輸出與 Python 版本完全一致。
- `install.sh`：將技能（`SKILL.md`、`rules/`、`genres/`、`scripts/`）安裝至 `~/.agents/skills/humanize-multilingual`，並自動建立符號連結到系統中偵測到的代理程式技能資料夾（加上 `--uninstall` 可完整移除）。

## 快速開始

### 1. 安裝代理程式技能（預設使用 Python 3，零相依）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

安裝完成後，可請代理程式套用 `humanize-multilingual` 技能潤飾單一檔案或語系資料夾，或直接執行 Python 檢查器：

```bash
# 指定語言與文體掃描檔案或資料夾
python3 scripts/check_humanize.py scan --lang zh-Hant --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# 驗證改寫前後的結構與數據是否完好
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 選用：安裝獨立 Rust CLI (`humanize-check`)

```bash
cargo install --path cli
```

命令列參數（`--lang`、`--genre`、`--json`、`--strict`、`--patterns`）與 JSON 輸出格式皆與 Python 指令碼完全一致：

```bash
humanize-check scan --lang zh-Hant --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. 選用：加入自己的文風

把自己的寫作規則放在 `~/.agents/skills/humanize-multilingual/personal/`。技能讀完內建指南後會讀取 `<語言代碼>.md`（例如 `zh-Hant.md`），再用 `patterns.json` 掃描一次，格式與 [`rules/patterns.json`](../../rules/patterns.json) 相同。重新安裝或執行 `--uninstall` 都會保留這個資料夾，Git 也會忽略它。

## 支援語言 (`--lang`)

[`rules/patterns.json`](../../rules/patterns.json) 共收錄 **83 條規則**（11 條共通規則，含 8 條文體專屬規則 + 72 條語言專屬規則）：

| 語言 | 語系碼 | 在地化 README | 規則指南 | 規則數 | 檢查重點 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | 誇飾動詞、迴避連綴動詞、話語標記、模糊權威引用、句尾分詞構句 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | `~에 있어서` 直譯、無生物主詞、雙重被動、教科書式開場、對比套語 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | 模糊結尾（`ではないでしょうか`）、`静かに無視` 直譯、`〜することができます`、過度使用 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`、假口語開場、流行黑話（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台灣） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | AI 套詞與 29 組台灣技術詞彙把關（`代碼`→`程式碼`、`緩存`→`快取`、`進程`→`行程` 等） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | 英文直譯（`APIs`、`sumérgete`、`desbloquear potencial`）、假二分法、句尾副動詞 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`、宏大開場、過度名詞化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`、`adresser un problème`、`pierre angulaire`、申論式套話、二元對比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`、歐洲葡語混入（`ficheiro`/`utilizador`/`ecrã`）、句尾動名詞 |

## 測試

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

只要已建置 `cli/target/debug/humanize-check`，`tests/test_checker.py` 便會一併執行 Python 單元測試，以及涵蓋所有 `--genre` 篩選條件的 Python／Rust 輸出一致性測試。

## 致謝與授權條款

本專案內所有規則檔、文體指南、指令碼、Rust 原始碼與測試皆為從頭撰寫。參考過的單一語言開源專案與各語系社群文風討論整理於 [CREDITS.md](../../CREDITS.md)。

採用 [MIT License](../../LICENSE) 釋出。
