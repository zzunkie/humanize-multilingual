# humanize-multilingual

[English](../../README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文** | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

面向 **9 种语言 × 7 种体裁**的智能体技能包，内置零依赖 **Python 检查器**与单二进制 **Rust CLI**，用于识别并改写 AI 写作腔和英文直译翻译腔。

- **9 种语言**：`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7 种体裁**：`ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

支持 **Claude Code**、**Codex**、**Antigravity CLI** 和 **Cursor**。这套规则整理自多语言网站与技术文档的日常润色实践，并结合了各母语社区对 AI 文风的研究总结。

## 工作流程

本工具不做粗暴的词表替换，也不会把所有文本磨平为千篇一律的干巴巴口吻，而是遵循**“保留各体裁的写作目的，只剥离 AI 写作腔”**的原则。例如，社交帖（`sns`）不会为了显得克制而删掉读者互动，而是把千篇一律的引流套话换成紧扣帖文语境的具体提问；方案与演示文稿（`deck`）则会把防御性的免责套话压缩成一行简洁的事实脚注。

整体按三步闭环完成润色与校验：

1. **前置扫描 (`scan`)**：Python 或 Rust 检查器读取文件（自动跳过代码块与行内代码），按精确行号标出 `warn`（高置信度 AI 套词、英文直译、地区用词串味、体裁专属套话）和 `info`（需结合语境判断的表达提示）。检查器只读不写，不会改动源文件。
2. **体裁感知智能体改写**：编程智能体结合扫描报告，同时读取对应语言的 [`rules/<lang>.md`](../../rules/zh-Hans.md) 与对应体裁的 [`genres/<genre>.md`](../../genres/ui.md) 指南，将文字改写得贴合母语习惯与发布媒介。
3. **复扫与保真校验 (`scan` + `fidelity`)**：再次运行 `scan --lang <code|auto> --genre <genre>` 确认告警已清除，再通过 `fidelity <原文> <改写后>` 校验数字、URL、脚注、代码块、YAML `slug`/`date`、JSON 键名和 `{n}` 占位符均未丢失或篡改。两项命令在检测到问题时均返回退出码 `1`，可直接接入 CI 或 pre-commit 钩子。

## 改写示例

以下示例均在不改动事实、范围与数字的前提下（`fidelity` PASS），仅针对各自体裁剥离 AI 写作腔与翻译腔。

### 1. 产品 UI 文案 (`--genre ui`)

修改前：

```text
标题：轻量、无缝赋能的极致开发工作区。
空状态：当前尚无项目。立即创建一个项目，在当地开启高效的开发体验！
错误提示：发生了一个意外错误，请稍后重试。
```

修改后：

```text
标题：轻量、不干扰原配置的多项目工作区。
空状态：还没有项目。打开一个文件夹即可开始第一项任务。
错误提示：请求未能保存，请稍后再试。
```

改动原因：删去空泛营销词（`无缝`、`赋能`、`极致`）、英文直译（`在当地`）和官僚式报错（`发生了一个意外错误`），让每句文案直接交代现状或下一步操作。

### 2. 社交动态 (`--genre sns` · LinkedIn, X, Threads)

修改前 (`sns-draft.md`)：

```text
说实话，🚀
拖慢团队效率的不是工作量本身，而是多余的例会。

总而言之，把每周 4 场例会改成异步文档后，每人每周省下 3 小时，清晰的规则对加快决策至关重要：
✨ 没有书面议程的会议直接取消
✨ 结论写成 5 行文档留档
✨ 补充讨论都在文档评论串里完成

归根结底，效率的底层逻辑在于机制。你们怎么看？欢迎在评论区留言！👇
```

检查器输出：

```text
$ humanize-check scan --lang zh-Hans --genre sns sns-draft.md
sns-draft.md:1 [zh-Hans/GENRE-SNS-02/warn] '说实话，' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-draft.md:2 [zh-Hans/ZH-04/warn] '不是工作量本身，而是' -> 高频 AI 伪对立句式（不是……而是……）；若无真实误区需反驳，请直接陈述。
sns-draft.md:4 [zh-Hans/ZH-01/warn] '总而言之' -> 常见中文 AI 套词或空泛修饰。
sns-draft.md:4 [zh-Hans/ZH-01/warn] '至关重要' -> 常见中文 AI 套词或空泛修饰。
sns-draft.md:9 [zh-Hans/GENRE-SNS-01/warn] '欢迎在评论区留言' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
sns-draft.md:9 [zh-Hans/ZH-01/warn] '归根结底' -> 常见中文 AI 套词或空泛修饰。
sns-draft.md:9 [zh-Hans/ZH-05/warn] '底层逻辑' -> 空洞大厂黑话或夸张物理隐喻；替换为具体指标或实现。
Summary: 7 warn, 0 info across 1 file(s).
```

按照 [`rules/zh-Hans.md`](../../rules/zh-Hans.md) 与 [`genres/sns.md`](../../genres/sns.md) 改写后 (`sns-final.md`)：

```text
把每周 4 场例会改成简短的异步文档后，每人每周省下了 3 小时。

我们只定了三条规则：没有书面议程就不开会，结论写成 5 行文档，后续问题留在评论串里讨论。

停掉这些例会后，决策速度立刻变快了。你们团队精简例会时，最先砍掉的是哪一类会？
```

改动原因：去掉做作开场（`说实话，🚀`）、emoji 列表墙、伪对立句式（`不是……而是……`）和大厂黑话（`底层逻辑`），同时保留社交帖的互动目的，把模板引流句（`欢迎在评论区留言！`）换成紧扣主题的具体问题。

改写后校验：

```text
$ humanize-check scan --lang zh-Hans --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-draft.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. 方案 / 演示文稿 (`--genre deck`)

修改前：

```text
标题：API 响应延迟优化方案：边缘缓存引入预期成效
正文：高峰时段 38% 的商品目录请求超过 800 ms。本方案无缝为 64% 的只读流量接入边缘缓存，为性能优化提供抓手。
脚注：备注：数据基于 30 天预发样本测算，仅供参考，不构成承诺。2 周上线周期视基础设施准备情况可能调整。
```

修改后：

```text
标题：高峰时段 38% 的商品目录请求超过 800 ms，边缘缓存可覆盖其中 64% 的只读流量。
正文：高峰期商品目录变慢会拖累结账页面体验。将只读商品响应缓存到边缘节点后，中位延迟可控制在 120 ms 以内。
脚注：30 天预发样本 · 标准上线周期 2 周。
```

改动原因：把冒号副标题改成一眼可见的结论句，删掉空洞修饰（`无缝`、`抓手`），并将防御性免责声明（`仅供参考，不构成承诺`）压缩为一行简洁的事实口径说明。

其余 8 种语言的 3 类体裁母语示例收录在顶部各本地化 README 中。

## 支持体裁 (`--genre`)

| 体裁 | 指南 | 保留的写作目的 | 剥离的 AI 痕迹 |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | 简短标签、清晰的下一步操作 | 直译界面用语、官僚式报错、打气式空状态文案 |
| `sns` | [genres/sns.md](../../genres/sns.md) | 交流口吻、贴合上下文的互动提问 | 做作开场白、emoji 列表墙、伪对立金句、模板引流 CTA |
| `deck` | [genres/deck.md](../../genres/deck.md) | 一眼扫清的结论、客观的口径说明 | 冒号副标题、防御性免责套话、空洞 B2B 黑话 |
| `blog` | [genres/blog.md](../../genres/blog.md) | 作者第一人称视角、完整论证与实测数据 | 教科书式宏大开篇、无生命主语、硬凑总结段 |
| `email` | [genres/email.md](../../genres/email.md) | 得体礼貌、明确的诉求与截止时间 | 套话问候开头、过度卑微的收尾客套 |
| `report` | [genres/report.md](../../genres/report.md) | 结论前置（BLUF）、明确责任人与日期 | 模糊评价（`总体呈现积极态势`）、被动语态回避责任 |
| `docs` | [genres/docs.md](../../genres/docs.md) | 准确的命令、默认值与边界条件 | 营销形容词（`强大且直观`）、励志式前言 |

## 仓库内容

- [`SKILL.md`](../../SKILL.md)：共享改写约束（禁止编造数据、保留代码围栏、Markdown front matter、URL、脚注和 JSON 键）以及 9 语言 × 7 体裁路由说明。
- [`rules/patterns.json`](../../rules/patterns.json)：Python 与 Rust 共同读取的 **83 条正则规则**单一事实来源（11 条通用规则，含 8 条体裁专属规则 + 72 条分语言规则）。
- [`rules/<lang>.md`](../../rules/zh-Hans.md) 与 [`genres/<genre>.md`](../../genres/ui.md)：各语言与各文档体裁的原创润色指南。
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py)：仅依赖 Python 3 标准库的本地 CLI，克隆后立即可用。
- `cli/` (`humanize-check`)：独立 Rust 命令行工具（仅依赖 `regex`、`serde`、`serde_json`），编译时内嵌 `rules/patterns.json`，CI 持续验证其与 Python 版输出一致。
- `install.sh`：将技能（`SKILL.md`、`rules/`、`genres/`、`scripts/`）安装到 `~/.agents/skills/humanize-multilingual` 并自动软链到已检测到的智能体技能目录（运行 `--uninstall` 可完整卸载）。

## 快速开始

### 1. 安装智能体技能（默认使用 Python 3，零依赖）

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

随后让编程智能体调用 `humanize-multilingual` 技能润色指定文件或语言目录，也可以直接调用 Python 检查器：

```bash
# 按语言与体裁扫描单个文件或目录
python3 scripts/check_humanize.py scan --lang zh-Hans --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# 校验改写前后各项不变量是否保持一致
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 可选：安装独立 Rust CLI (`humanize-check`)

```bash
cargo install --path cli
```

参数（`--lang`、`--genre`、`--json`、`--strict`、`--patterns`）与 JSON 输出结构均与 Python 脚本完全一致：

```bash
humanize-check scan --lang zh-Hans --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. 可选：添加自己的文风

把自己的写作规则放在 `~/.agents/skills/humanize-multilingual/personal/`。技能读完内置指南后会读取 `<语言代码>.md`（例如 `zh-Hans.md`），再用 `patterns.json` 扫描一遍，格式与 [`rules/patterns.json`](../../rules/patterns.json) 相同。重新安装或运行 `--uninstall` 都会保留该文件夹，Git 也会忽略它。

## 支持语言 (`--lang`)

[`rules/patterns.json`](../../rules/patterns.json) 共收录 **83 条规则**（11 条通用规则，含 8 条体裁专属规则 + 72 条语言专用规则）：

| 语言 | 代码 | 本地化 README | 规则指南 | 规则数 | 核心关注点 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | 夸大动词、回避系动词、高频话语标记、模糊权威引用、尾部现在分词 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | `~에 있어서` 翻译腔、无生命主语、双重被动、教科书开头、固定对比句式 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | 含糊句尾（`ではないでしょうか`）、`静かに無視` 直译、`〜することができます`、滥用 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`、假口语开场、大厂黑话（`底层逻辑`/`抓手`）、`进行+动词`、`在当地` |
| 繁體中文（台湾） | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | AI 套词以及 29 组两岸技术术语隔离（`代碼`→`程式碼`、`緩存`→`快取` 等） |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | 英文直译（`APIs`、`sumérgete`、`desbloquear potencial`）、伪二分法、句尾副动词 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`、宏大开场、重度名词化 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`、`adresser un problème`、`pierre angulaire`、议论文套话、二元对比 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`、欧葡混入（`ficheiro`/`utilizador`/`ecrã`）、句尾动名词 |

## 测试

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

当 `cli/target/debug/humanize-check` 已构建时，`tests/test_checker.py` 会同时运行 Python 单元测试以及覆盖全部 `--genre` 过滤器的 Python 与 Rust 输出一致性校验。

## 致谢与许可证

本仓库的全部规则文件、体裁指南、脚本、Rust 源码与测试均为从零编写。参考过的单语言开源项目及各母语社区文风讨论整理在 [CREDITS.md](../../CREDITS.md)。

基于 [MIT License](../../LICENSE) 开源发布。
