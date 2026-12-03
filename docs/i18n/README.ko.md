# humanize-multilingual

[English](../../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

**9개 언어**에서 AI 특유의 상투어와 영어 직역 번역투를 걷어내는 에이전트 스킬 팩입니다. 외부 의존성이 없는 **Python 검사기**와 단일 바이너리 **Rust CLI**를 함께 쓸 수 있습니다.

`en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`

**Claude Code**, **Codex**, **Antigravity CLI**, **Cursor**에서 동작합니다. [Yardlet](https://github.com/zzunkie/yardlet)의 9개 언어 제품 사이트와 다국어 기술 블로그 117편을 다듬으면서 만들었고, 각 언어권 개발자 커뮤니티에서 정리된 AI 문체 패턴을 반영했습니다.

## 동작 방식

특정 단어를 기계적으로 치환하거나 글쓰기를 막지 않고, 세 단계 검증 루프로 문장을 다듬습니다.

1. **사전 검사 (`scan`)**: Python 또는 Rust 검사기가 파일을 읽어(코드 블록과 인라인 코드는 자동 제외) `warn`(확실한 AI 상투어, 영어 직역, 지역 용어 혼입)과 `info`(문맥을 보고 판단할 문체 신호)를 줄 번호와 함께 출력합니다. 파일은 수정하지 않습니다.
2. **에이전트 윤문**: 코딩 에이전트가 검사 결과와 해당 언어의 [`rules/<lang>.md`](../../rules/ko.md) 가이드를 함께 읽고, 원어민 개발자가 처음부터 직접 쓴 문장으로 다듬습니다.
3. **사후 검사 및 보존 검증 (`scan` + `fidelity`)**: `scan`을 다시 돌려 남은 경고를 확인하고, `fidelity <원본> <수정본>`으로 숫자, URL, 각주, 코드 블록, YAML `slug`/`date`, JSON 키, `{n}` 자리표시자가 그대로인지 검증합니다. 위반이 있으면 종료 코드 `1`을 반환하므로 CI나 pre-commit 훅에도 바로 붙일 수 있습니다.

## 윤문 예시

아래 예시는 모두 사실, 범위, 숫자를 그대로 유지하면서(`fidelity` PASS) AI 특유의 상투어와 영어 직역 번역투만 걷어낸 결과입니다.

### 1. 제품 소개·UI 문구 (영어 직역 번역투 정리)

수정 전:

```text
가볍고, 간섭하지 않으면서도 다재다능한 ADE.
Yardlet은 훅이나 래퍼 없이, 에이전트 설정에 아무것도 쓰지 않고 하나의 네이티브 Mac 앱에서 여러 CLI를 나란히 실행하는 기능을 제공합니다.
```

수정 후:

```text
가볍고, 순정 그대로 쓰면서도 다재다능한 ADE.
Yardlet은 여러 에이전트 CLI를 네이티브 Mac 앱 하나에서 나란히 실행합니다. 훅이나 래퍼를 쓰지 않고, 에이전트 설정에도 아무것도 쓰지 않습니다.
```

변경 이유: `non-intrusive` 직역(`간섭하지 않으면서도`)과 범용 동사(`~기능을 제공합니다`)를 걷어내고, 조건이 길게 얽힌 한 문장을 동작과 제약 두 문장으로 나눴습니다.

### 2. 기술 블로그 문단 (LLM 문체를 실무자 문장으로)

수정 전 (`draft-blog.md`):

```text
흔히 캐시 적중률만 높이면 토큰 비용 관리에 있어서 문제가 자연스럽게 해결된다고 생각하기 쉽습니다.
하지만 8일간의 세션을 분석한 결과가 보여 주는 그림은 다릅니다.
실제로, 전체 토큰의 98%가 캐시 읽기였지만 비용 비중은 52%에 불과했습니다.
결론적으로 핵심은 적중률 자체가 아니라, 캐시가 한 번 깨질 때 치르는 쓰기 비용입니다.
```

검사기 출력:

```text
$ humanize-check scan --lang ko draft-blog.md
draft-blog.md:1 [ko/KO-05/warn] '에 있어서' -> 영어 번역투 '~에 있어서'; '~에서' 또는 '~할 때'로 교체.
draft-blog.md:3 [ko/KO-09/info] '실제로,' -> 짧은 부사 뒤 영어식 쉼표 남용.
draft-blog.md:4 [ko/KO-03/warn] '결론적으로' -> 서두 예고·결말 요약·어시스턴트 상투구.
Summary: 2 warn, 1 info across 1 file(s).
```

[`rules/ko.md`](../../rules/ko.md)를 적용해 다듬은 결과 (`final-blog.md`, 같은 세 문장 흐름과 같은 수치):

```text
캐시 적중률이 높으면 비용도 낮을 거라 생각했는데, 8일간 세션을 집계해 보니 달랐습니다.
전체 토큰의 98%가 캐시 읽기였지만 비용 비중은 52%뿐이었습니다.
적중률이 높아도 캐시가 한 번 깨질 때 드는 쓰기 단가가 훨씬 비싸기 때문입니다.
```

변경 이유: 영어 번역투(`에 있어서`), 영어식 쉼표(`실제로,`), 교과서식 결론 표지(`결론적으로`)와 군더더기 도입을 걷어내고, 사실과 수치(`8`, `98%`, `52%`)는 그대로 살려 세 문장으로 다듬었습니다.

수정 후 검증:

```text
$ humanize-check scan --lang ko --strict final-blog.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity draft-blog.md final-blog.md
PASS: fidelity invariants preserved.
```

## 구성 파일

- [`SKILL.md`](../../SKILL.md): 공통 보존 규칙(숫자 임의 생성 금지, 코드 펜스·Markdown front matter·URL·각주·JSON 키 유지)과 언어별 라우팅 정의.
- [`rules/patterns.json`](../../rules/patterns.json): Python과 Rust가 동일하게 읽는 **59개 정규식 규칙**(공통 3개 + 9개 언어별 56개)의 단일 원본.
- [`rules/<lang>.md`](../../rules/ko.md): 9개 언어별 AI 상투어, 영어 직역, 지역 기술 용어(`zh-Hant` 대만 용어 vs. `zh-Hans`, `pt-BR` vs. 유럽 포르투갈어)와 문장 구조 가이드.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): 외부 패키지 없이 Python 3 표준 라이브러리만으로 바로 실행하는 기본 검사기.
- `cli/` (`humanize-check`): 컴파일 시 `rules/patterns.json`을 내장하는 독립 실행형 Rust CLI (`regex`, `serde`, `serde_json`만 의존). CI에서 Python 출력과 동일성을 검증합니다.
- `install.sh`: 스킬을 `~/.agents/skills/humanize-multilingual`에 설치하고 감지된 에이전트 스킬 디렉터리에 심볼릭 링크를 연결합니다(`--uninstall`로 깔끔하게 제거).

## 빠른 시작

### 1. 에이전트 스킬 설치 (Python 3만으로 즉시 실행)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

설치 후 코딩 에이전트에게 `humanize-multilingual` 스킬로 문서나 다국어 폴더를 다듬어 달라고 요청하거나, Python 검사기를 직접 실행합니다.

```bash
# 파일 또는 디렉터리 검사 (경로와 문자로 언어 자동 감지)
python3 scripts/check_humanize.py scan path/to/posts/

# 특정 언어를 지정해 JSON으로 출력
python3 scripts/check_humanize.py scan --lang ko --json i18n/ko.json

# 윤문 전후 보존 항목 검증
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 선택 사항: 독립 실행형 Rust CLI (`humanize-check`) 설치

CI 파이프라인, pre-commit 훅, 대형 다국어 저장소에서 단일 네이티브 바이너리가 필요할 때 설치합니다.

```bash
cargo install --path cli
```

Python 스크립트와 플래그 및 JSON 스키마가 완전히 같고, `rules/patterns.json`을 바이너리 안에 포함하므로 어느 디렉터리에서나 실행됩니다(`--patterns path/to/custom.json`으로 규칙 파일 교체 가능).

```bash
humanize-check scan path/to/posts/
humanize-check scan --lang ko --strict docs/ko/
humanize-check fidelity original.md rewritten.md
```

## 지원 언어

공통 규칙 3개(`COMMON-01`~`03`)와 언어별 규칙 56개를 합쳐 총 **59개 규칙**이 [`rules/patterns.json`](../../rules/patterns.json)에 정의되어 있습니다.

| 언어 | 코드 | 번역 README | 규칙 가이드 | 규칙 수 | 주요 점검 항목 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 7 | 과장 동사, 계사 회피, 담화 표지, 모호한 권위 인용, 분사구문 꼬리 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 9 | `~에 있어서` 번역투, 무생물 주어, 이중 피동, 교과서 서론, 대조 공식 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 7 | 모호한 어미(`ではないでしょうか`), `静かに無視` 직역, `〜することができます`, 과도한 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 6 | `不是……而是……`, 가짜 구어체 서두, 유행어(`底层逻辑`/`抓手`), `进行+动词`, `在当地` |
| 繁體中文 (대만) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 4 | AI 상투어 및 대만 표준 기술 용어 29종 검사(`代碼`→`程式碼`, `緩存`→`快取` 등) |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 6 | 영어 직역(`CLIs`, `sumérgete`, `desbloquear potencial`), 거짓 이분법, 후치 분사 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 5 | `nahtlos`/`Wandteppich`/`facettenreich`, 거창한 서두, 과도한 명사화 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 6 | `faire du sens`, `adresser un problème`, `pierre angulaire`, 논술식 서론, 이항 대조 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 6 | `divisor de águas`/`mergulhar`, PT-PT 혼입(`ficheiro`/`utilizador`/`ecrã`), 후치 분사 |

## 테스트

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`cli/target/debug/humanize-check`가 빌드된 상태에서는 `tests/test_checker.py`가 Python 단위 테스트와 Python-Rust 출력 동등성 테스트를 함께 실행합니다.

## 크레딧 및 라이선스

이 저장소의 규칙 파일, 스크립트, Rust 코드, 테스트는 모두 새로 작성했습니다. 참고한 오픈소스 단일 언어 프로젝트와 각 언어권 문체 논의는 [CREDITS.md](../../CREDITS.md)에 정리했습니다.

[MIT License](../../LICENSE)로 배포합니다.
