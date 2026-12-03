# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

面向 **9 种语言**的智能体技能包，内置零依赖 **Python 检查器**与单二进制 **Rust CLI**，用于识别并改写 AI 写作腔和英文直译翻译腔。

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

支持 **Claude Code**、**Codex**、**Antigravity CLI** 和 **Cursor**。这套规则诞生于润色 [Yardlet](https://github.com/zzunkie/yardlet) 的 9 语言产品站点与 117 篇本地化技术博客的实战，并结合了各母语技术社区对 AI 文风的研究总结。

## 工作流程

本工具不做粗暴的词表替换，也不强行拦截写作，而是按三步闭环完成润色与校验：

1. **前置扫描 (`scan`)**：Python 或 Rust 检查器读取文件（自动跳过代码块与行内代码），按精确行号标出 `warn`（高置信度 AI 套词、英文直译、地区用词串味）和 `info`（需结合语境判断的表达提示）。检查器只读不写，不会改动源文件。
2. **智能体改写**：编程智能体结合扫描报告与对应语言的 [`rules/<lang>.md`](../../rules/zh-Hans.md) 指南重写段落，让文字接近母语工程师直接撰写的克制口吻。
3. **复扫与保真校验 (`scan` + `fidelity`)**：再次运行 `scan` 确认告警已清除，再通过 `fidelity <原文> <改写后>` 校验数字、URL、脚注、代码块、YAML `slug`/`date`、JSON 键名和 `{n}` 占位符均未丢失或篡改。两项命令在检测到问题时均返回退出码 `1`，可直接接入 CI 或 pre-commit 钩子。

## 改写示例

以下示例均在不改动事实、范围与数字的前提下（`fidelity` PASS），仅去除 AI 写作腔与英文直译翻译腔。

### 1. 产品文案 / UI 文案（去除营销套话与英文直译）

修改前：

```text
值得注意的是，这款轻量原生 Mac 应用能够无缝赋能开发者，无需钩子或包装层，也不改动原有配置，即可在当地对多个代理 CLI 进行并行运行。
```

修改后：

```text
这款轻量原生 Mac 应用可在本地并行运行多个代理 CLI。
它不加钩子或包装层，也不会改动原有配置。
```

改动原因：删去套话与空泛营销词（`值得注意的是`、`无缝`、`赋能`），修正英文直译（`在当地`→`本地`）和名词化结构（`进行并行运行`），把长句拆成两句直陈。

### 2. 技术博客段落（将 LLM 腔改写为一线工程师口吻）

修改前 (`draft-blog.md`)：

```text
说白了，很多人以为只要缓存命中率够高，Token 成本就自然会降下来，但我们对 8 天的会话日志进行了分析后，看到了截然不同的真相。
值得一提的是，全部 Token 中有 98% 来自缓存读取，却只占总费用的 52%。
真正推高账单的不是命中率本身，而是缓存一旦失效后高得多的写入单价。
```

检查器输出：

```text
$ humanize-check scan --lang zh-Hans draft-blog.md
draft-blog.md:1 [zh-Hans/ZH-01/warn] '截然不同的真相' -> 常见中文 AI 套词或空泛修饰。
draft-blog.md:1 [zh-Hans/ZH-03/info] '进行了分析' -> 「进行 + 动词」名词化表达；可改为直接动词。
draft-blog.md:1 [zh-Hans/ZH-06/warn] '说白了，' -> 刻意营造口语感或英文冒号引导句式；直接进入事实。
draft-blog.md:2 [zh-Hans/ZH-01/warn] '值得一提的是' -> 常见中文 AI 套词或空泛修饰。
draft-blog.md:3 [zh-Hans/ZH-04/warn] '不是命中率本身，而是' -> 高频 AI 伪对立句式（不是……而是……）；若无真实误区需反驳，请直接陈述。
Summary: 4 warn, 1 info across 1 file(s).
```

按照 [`rules/zh-Hans.md`](../../rules/zh-Hans.md) 改写后 (`final-blog.md`，保持三句结构与原数据)：

```text
很多人以为缓存命中率高，Token 成本就会跟着降下来，但统计完 8 天的会话日志后发现并非如此。
全部 Token 中有 98% 来自缓存读取，但它们只占总费用的 52%。
即便命中率很高，只要缓存失效，重新写入的单价依然贵得多。
```

改动原因：去掉假口语开场（`说白了，`）、空泛套词（`值得一提的是`、`截然不同的真相`）、名词化动词（`进行了分析`）和伪对立句式（`不是……而是……`），完整保留 `8`、`98%`、`52%` 三项数据与推理链条。

改写后校验：

```text
$ humanize-check scan --lang zh-Hans --strict final-blog.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity draft-blog.md final-blog.md
PASS: fidelity invariants preserved.
```

## 仓库内容

- [`SKILL.md`](../../SKILL.md)：共享改写约束（禁止编造数据、保留代码围栏、Markdown front matter、URL、脚注和 JSON 键）以及多语言路由说明。
- [`rules/patterns.json`](../../rules/patterns.json)：Python 与 Rust 共同读取的 **59 条正则规则**单一事实来源（3 条通用规则 + 56 条分语言规则）。
- [`rules/<lang>.md`](../../rules/zh-Hans.md)：9 种语言的原创润色指南，覆盖高频 AI 套词、英文直译、地区术语对照（`zh-Hant` 台湾用语 vs. `zh-Hans`，`pt-BR` vs. 欧洲葡萄牙语）及句式示例。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py)：仅依赖 Python 3 标准库的本地 CLI，克隆后立即可用。
- `cli/` (`humanize-check`)：独立 Rust 命令行工具（仅依赖 `regex`、`serde`、`serde_json`），编译时内嵌 `rules/patterns.json`，CI 持续验证其与 Python 版输出一致。
- `install.sh`：将技能安装到 `~/.agents/skills/humanize-multilingual` 并自动软链到已检测到的智能体技能目录（运行 `--uninstall` 可完整卸载）。

## 快速开始

### 1. 安装智能体技能（默认使用 Python 3，零依赖）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

随后让编程智能体调用 `humanize-multilingual` 技能润色指定文件或语言目录，也可以直接调用 Python 检查器：

```bash
# 扫描单个文件或目录（按路径和字符自动识别语言）
python3 scripts/check_humanize.py scan path/to/posts/

# 指定语言并输出 JSON 报告
python3 scripts/check_humanize.py scan --lang zh-Hans --json i18n/zh-Hans.json

# 校验改写前后各项不变量是否保持一致
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 可选：安装独立 Rust CLI (`humanize-check`)

如果要在 CI 流水线、pre-commit 钩子或大型多语言仓库中使用单个原生二进制文件，可以编译安装 Rust CLI：

```bash
cargo install --path cli
```

参数与 JSON 输出结构与 Python 脚本完全一致，规则文件已内嵌在二进制中，可在任意目录直接运行（也可通过 `--patterns path/to/custom.json` 指定自定义规则）：

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang zh-Hans --strict docs/zh-Hans/
humanize-check fidelity original.md rewritten.md
```

## 支持语言

[`rules/patterns.json`](../../rules/patterns.json) 共收录 **59 条规则**（3 条通用规则 `COMMON-01`~`03` + 56 条语言专用规则）：

| 语言 | 代码 | 本地化 README | 规则指南 | 规则数 | 核心关注点 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | 夸大动词、回避系动词、高频话语标记、模糊权威引用、尾部现在分词 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | `~에 있어서` 翻译腔、无生命主语、双重被动、教科书开头、固定对比句式 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | 含糊句尾（`ではないでしょうか`）、`静かに無視` 直译、`〜することができます`、滥用 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`、假口语开场、大厂黑话（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台湾） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | AI 套词以及 29 组两岸技术术语隔离（`代碼`→`程式碼`、`緩存`→`快取` 等） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | 英文直译（`CLIs`、`sumérgete`、`desbloquear potencial`）、伪二分法、句尾副动词 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`、宏大开场、重度名词化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`、`adresser un problème`、`pierre angulaire`、议论文套话、二元对比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`、欧葡混入（`ficheiro`/`utilizador`/`ecrã`）、句尾动名词 |

## 测试

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

当 `cli/target/debug/humanize-check` 已构建时，`tests/test_checker.py` 会同时运行 Python 单元测试以及 Python 与 Rust 的输出一致性校验。

## 致谢与许可证

本仓库的全部规则文件、脚本、Rust 源码与测试均为从零编写。参考过的单语言开源项目及各母语社区文风讨论整理在 [CREDITS.md](../../CREDITS.md)。

基于 [MIT License](../../LICENSE) 开源发布。
