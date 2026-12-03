# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | **繁體中文** | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

支援 **9 種語言**的代理程式技能套件，同時內附零相依的 **Python 檢查器**與單一執行檔 **Rust CLI**，用來移除 AI 寫作腔與英文直譯翻譯腔，並在繁體中文環境中把關台灣慣用技術詞彙。

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

適用於 **Claude Code**、**Codex**、**Antigravity CLI** 與 **Cursor**。這套規則源自整理 [Yardlet](https://github.com/zzunkie/yardlet) 的 9 語系產品網站與 117 篇多語技術部落格文章，並納入各語系開發者社群對 AI 文風的研究整理。

## 運作方式

這套工具不會盲目批次取代詞彙，也不會強行阻擋寫作，而是以三步驟迴圈完成檢查與潤飾：

1. **前置掃描 (`scan`)**：Python 或 Rust 檢查器會讀取檔案（自動略過程式碼區塊與行內程式碼），以精確行號標出 `warn`（高確信度 AI 套詞、英文直譯、中國大陸慣用語混入）與 `info`（需視語境判斷的風格提示）。檢查器絕不改寫原始檔案。
2. **代理程式改寫**：寫程式代理程式會同時讀取掃描報告與對應語言的 [`rules/<lang>.md`](../../rules/zh-Hant.md) 指南，將段落改寫成台灣工程師直接撰寫的自然語氣。
3. **複掃與保真驗證 (`scan` + `fidelity`)**：再次執行 `scan` 確認告警歸零，並用 `fidelity <原文> <改寫後>` 檢查數字、URL、註腳、程式碼區塊、YAML `slug`/`date`、JSON 鍵名與 `{n}` 預留位置是否完好。兩支指令在偵測到違規時都會回傳結束碼 `1`，可直接接進 CI 或 pre-commit 掛鉤當作把關門檻。

## 改寫範例

以下範例都會完整保留原本的事實、範圍與數字（`fidelity` PASS），只移除 AI 套詞、翻譯腔與非台灣慣用技術詞彙。

### 1. 產品文案 / 介面文字（修正中國大陸用語混入與誇飾詞）

修改前：

```text
這個輕量原生 Mac 客戶端能在默認設定下無縫並行執行多個智能體進程，直接讀取本機緩存，不加掛鉤或包裝層，也不改動原本的設定檔。
```

修改後：

```text
這個輕量原生 Mac 用戶端會用預設設定並行執行多個代理行程，直接讀取本機快取。
它不加掛鉤或包裝層，也不會改動原本的設定檔。
```

改寫原因：將中國大陸技術詞彙改為台灣慣用語（`客戶端`→`用戶端`、`默認`→`預設`、`智能體`→`代理`、`進程`→`行程`、`緩存`→`快取`），刪去誇飾詞（`無縫`）並將長句拆成兩句。

### 2. 技術部落格段落（將 AI 寫作腔改為台灣工程師語氣）

修改前 (`draft-blog.md`)：

```text
值得注意的是，許多開發者以為只要拉高緩存命中率，Token 成本就會自然下降。
但我們對 8 天的工作階段調用記錄進行了分析後發現，雖然 98% 的 Token 來自緩存讀取，卻只佔總費用的 52%。
這意味著推高帳單的不是命中率本身，而是緩存失效時貴上許多的寫入單價。
```

檢查器輸出：

```text
$ humanize-check scan --lang zh-Hant draft-blog.md
draft-blog.md:1 [zh-Hant/ZHT-01/warn] '值得注意的是' -> 常見 AI 套詞、誇飾成語或空泛轉折。
draft-blog.md:1 [zh-Hant/ZHT-02/warn] '緩存' -> 混入中國大陸技術慣用語；請改為台灣常用詞（行程、用戶端、程式碼、快取、執行緒、變數、非同步、資料庫、欄位、介面、呼叫、登入等）。
draft-blog.md:2 [zh-Hant/ZHT-02/warn] '調用' -> 混入中國大陸技術慣用語；請改為台灣常用詞（行程、用戶端、程式碼、快取、執行緒、變數、非同步、資料庫、欄位、介面、呼叫、登入等）。
draft-blog.md:2 [zh-Hant/ZHT-02/warn] '緩存' -> 混入中國大陸技術慣用語；請改為台灣常用詞（行程、用戶端、程式碼、快取、執行緒、變數、非同步、資料庫、欄位、介面、呼叫、登入等）。
draft-blog.md:2 [zh-Hant/ZHT-03/info] '進行了分析' -> 「進行 + 動詞」名詞化表達；可改為直接動詞。
draft-blog.md:3 [zh-Hant/ZHT-01/warn] '這意味著' -> 常見 AI 套詞、誇飾成語或空泛轉折。
draft-blog.md:3 [zh-Hant/ZHT-02/warn] '緩存' -> 混入中國大陸技術慣用語；請改為台灣常用詞（行程、用戶端、程式碼、快取、執行緒、變數、非同步、資料庫、欄位、介面、呼叫、登入等）。
draft-blog.md:3 [zh-Hant/ZHT-04/warn] '不是命中率本身，而是' -> AI 演講式對比套話或中國行銷用語。
Summary: 7 warn, 1 info across 1 file(s).
```

依照 [`rules/zh-Hant.md`](../../rules/zh-Hant.md) 改寫後 (`final-blog.md`，維持三句脈絡與相同數據)：

```text
許多開發者以為只要快取命中率夠高，Token 成本就會跟著下降，但統計完 8 天的工作階段呼叫記錄後發現並非如此。
全部 Token 中有 98% 來自快取讀取，但這部分只佔總費用的 52%。
就算命中率很高，只要快取一失效，重新寫入的單價依然貴上許多。
```

改寫原因：移除 AI 轉折套詞（`值得注意的是`、`這意味著`）、演講式對比（`不是……而是……`）與名詞化動詞（`進行了分析`），同時將中國大陸用語（`緩存`、`調用`）改為台灣慣用詞（`快取`、`呼叫`），完整保留 `8`、`98%`、`52%` 三組數字。

改寫後驗證：

```text
$ humanize-check scan --lang zh-Hant --strict final-blog.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity draft-blog.md final-blog.md
PASS: fidelity invariants preserved.
```

## 套件內容

- [`SKILL.md`](../../SKILL.md)：共用編修不變條件（不憑空新增數據，完整保留程式碼圍欄、Markdown front matter、URL、註腳與 JSON 鍵名）以及多語系路由規則。
- [`rules/patterns.json`](../../rules/patterns.json)：Python 與 Rust 共用的 **59 條正規表達式規則**單一來源（3 條共通規則 + 56 條語言專屬規則）。
- [`rules/<lang>.md`](../../rules/zh-Hant.md)：9 種語言的原創潤飾指南，涵蓋高頻 AI 套詞、英文直譯、地區技術詞彙把關（`zh-Hant` 台灣用語 vs. `zh-Hans`、`pt-BR` vs. 歐洲葡萄牙語）與前後對照範例。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py)：僅使用 Python 3 標準函式庫的本機 CLI，無須額外安裝套件即可執行。
- `cli/` (`humanize-check`)：獨立 Rust CLI（僅相依 `regex`、`serde`、`serde_json`），編譯時直接內嵌 `rules/patterns.json`，並在 CI 中驗證輸出與 Python 版本完全一致。
- `install.sh`：將技能安裝至 `~/.agents/skills/humanize-multilingual`，並自動建立符號連結到系統中偵測到的代理程式技能資料夾（加上 `--uninstall` 可完整移除）。

## 快速開始

### 1. 安裝代理程式技能（預設使用 Python 3，零相依）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

安裝完成後，可請代理程式套用 `humanize-multilingual` 技能潤飾單一檔案或語系資料夾，或直接執行 Python 檢查器：

```bash
# 掃描檔案或資料夾（依路徑與字元自動判斷語言）
python3 scripts/check_humanize.py scan path/to/posts/

# 指定語言並輸出 JSON 報告
python3 scripts/check_humanize.py scan --lang zh-Hant --json i18n/zh-Hant.json

# 驗證改寫前後的結構與數據是否完好
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 選用：安裝獨立 Rust CLI (`humanize-check`)

若需要在 CI 流程、pre-commit 掛鉤或大型多語系專案中使用單一原生執行檔，可編譯安裝 Rust CLI：

```bash
cargo install --path cli
```

命令列參數與 JSON 輸出格式與 Python 指令碼完全一致；規則檔已內嵌於執行檔中，在任何目錄都能直接執行（可用 `--patterns path/to/custom.json` 載入自訂規則）：

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang zh-Hant --strict docs/zh-Hant/
humanize-check fidelity original.md rewritten.md
```

## 支援語言

[`rules/patterns.json`](../../rules/patterns.json) 共收錄 **59 條規則**（3 條共通規則 `COMMON-01`~`03` + 56 條語言專屬規則）：

| 語言 | 語系碼 | 在地化 README | 規則指南 | 規則數 | 檢查重點 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | 誇飾動詞、迴避連綴動詞、話語標記、模糊權威引用、句尾分詞構句 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | `~에 있어서` 直譯、無生物主詞、雙重被動、教科書式開場、對比套語 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | 模糊結尾（`ではないでしょうか`）、`静かに無視` 直譯、`〜することができます`、過度使用 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`、假口語開場、流行黑話（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台灣） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | AI 套詞與 29 組台灣技術詞彙把關（`代碼`→`程式碼`、`緩存`→`快取`、`進程`→`行程` 等） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | 英文直譯（`CLIs`、`sumérgete`、`desbloquear potencial`）、假二分法、句尾副動詞 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`、宏大開場、過度名詞化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`、`adresser un problème`、`pierre angulaire`、申論式套話、二元對比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`、歐洲葡語混入（`ficheiro`/`utilizador`/`ecrã`）、句尾動名詞 |

## 測試

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

只要已建置 `cli/target/debug/humanize-check`，`tests/test_checker.py` 便會一併執行 Python 單元測試與 Python／Rust 輸出一致性測試。

## 致謝與授權條款

本專案內所有規則檔、指令碼、Rust 原始碼與測試皆為從頭撰寫。參考過的單一語言開源專案與各語系社群文風討論整理於 [CREDITS.md](../../CREDITS.md)。

採用 [MIT License](../../LICENSE) 釋出。
