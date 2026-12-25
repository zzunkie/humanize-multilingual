# humanize-multilingual

[English](../../README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-Hans.md) | [繁體中文](README.zh-Hant.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Português (BR)](README.pt-BR.md)

**9개 언어 × 7개 장르**에서 AI 특유의 상투어와 영어 직역 번역투를 걷어내는 에이전트 스킬 팩입니다. 외부 의존성이 없는 **Python 검사기**와 단일 바이너리 **Rust CLI**를 함께 쓸 수 있습니다.

- **9개 언어**: `en` · `ko` · `ja` · `zh-Hans` · `zh-Hant` · `es` · `de` · `fr` · `pt-BR`
- **7개 장르**: `ui` · `sns` · `deck` · `blog` · `email` · `report` · `docs`

**Claude Code**, **Codex**, **Antigravity CLI**, **Cursor**에서 동작합니다. 실제 다국어 문서·웹사이트 윤문 경험과 각 언어권 커뮤니티에서 정리된 AI 문체 패턴을 바탕으로 구성했습니다.

## 동작 방식

이 도구는 특정 단어를 기계적으로 치환하거나 모든 글을 똑같이 건조한 문체로 깎아내지 않습니다. **각 장르의 목적은 살리고 AI 티만 걷어내는** 원칙으로 동작합니다. 예를 들어 SNS 글(`sns`)에서는 독자 참여를 없애는 대신 복사·붙여넣기식 댓글 유도 문구를 글 맥락에 맞는 구체적 질문으로 바꾸고, 제안서·슬라이드(`deck`)에서는 변명조 면책 문구를 간결한 사실 주석 한 줄로 바꿉니다.

세 단계 루프로 문장을 다듬습니다.

1. **사전 검사 (`scan`)**: Python 또는 Rust 검사기가 파일을 읽어(코드 블록과 인라인 코드는 자동 제외) `warn`(확실한 AI 상투어, 영어 직역, 지역 용어 혼입, 장르별 상투 표현)과 `info`(문맥을 보고 판단할 문체 신호)를 줄 번호와 함께 출력합니다. 파일은 수정하지 않습니다.
2. **장르 인식 에이전트 윤문**: 코딩 에이전트가 검사 결과와 함께 해당 언어의 [`rules/<lang>.md`](../../rules/ko.md) 및 해당 장르의 [`genres/<genre>.md`](../../genres/ui.md) 가이드를 읽고, 언어와 매체에 어울리는 자연스러운 문장으로 고칩니다.
3. **사후 검사 및 보존 검증 (`scan` + `fidelity`)**: `scan --lang <code|auto> --genre <genre>`를 다시 돌려 남은 경고를 확인하고, `fidelity <원본> <수정본>`으로 숫자, URL, 각주, 코드 블록, YAML `slug`/`date`, JSON 키, `{n}` 자리표시자가 그대로인지 검증합니다. 위반이 있으면 종료 코드 `1`을 반환하므로 CI나 pre-commit 훅에도 바로 붙일 수 있습니다.

## 윤문 예시

아래 예시는 모두 사실, 범위, 숫자를 그대로 유지하면서(`fidelity` PASS) 각 장르의 목적에 맞게 문체만 다듬은 결과입니다.

### 1. 제품 UI 문구 (`--genre ui`)

수정 전:

```text
헤드라인: 가볍고, 심리스하게 연동되는 혁신적인 워크스페이스.
빈 화면: 현재 프로젝트가 존재하지 않습니다. 지금 새 프로젝트를 생성하여 효율적인 워크플로를 시작해 보세요!
오류 메시지: 요청을 처리하는 중 예기치 않은 오류가 발생하였습니다. 잠시 후 다시 시도해 주시기 바랍니다.
```

수정 후:

```text
헤드라인: 가볍고 별도 설정 없이 바로 쓰는 팀 워크스페이스.
빈 화면: 아직 프로젝트가 없습니다. 폴더를 열어 첫 작업을 시작하세요.
오류 메시지: 요청을 저장하지 못했습니다. 잠시 후 다시 시도하세요.
```

변경 이유: 영어 직역·과장 형용사(`심리스하게`, `혁신적인`), 관료식·과공손 오류 문구(`존재하지 않습니다`, `발생하였습니다`, `시도해 주시기 바랍니다`), 응원조 빈 화면 문구(`효율적인 워크플로를 시작해 보세요!`)를 걷어내고 사용자가 겪은 상황과 다음 행동을 바로 알 수 있게 다듬었습니다.

### 2. 소셜 게시물 (`--genre sns` · LinkedIn, X, Threads)

수정 전 (`sns-draft.md`):

```text
솔직히 말씀드릴게요. 🚀
팀 생산성을 막는 진짜 문제는 업무량이 아닙니다. 불필요한 정기 회의입니다.

실제로, 매주 4개의 정기 회의를 비동기 문서로 바꾼 뒤 1인당 주 3시간을 아꼈습니다. 의사결정에 있어서 명확한 규칙이 중요한 역할을 합니다.
✨ 안건 없는 회의는 바로 취소
✨ 결정 사항은 5줄 문서로 정리
✨ 추가 질문은 문서 스레드에서 해결

결론적으로 도구가 아니라 일하는 방식이 바뀝니다. 여러분은 어떻게 생각하시나요? 댓글로 경험을 나눠 주세요! 👇
```

검사기 출력:

```text
$ humanize-check scan --lang ko --genre sns sns-draft.md
sns-draft.md:1 [ko/GENRE-SNS-02/warn] '솔직히 말씀드릴게요' -> Theatrical SNS opener; open directly with the concrete event, result, or observation.
sns-draft.md:4 [ko/KO-05/warn] '에 있어서' -> 영어 번역투 '~에 있어서'; '~에서' 또는 '~할 때'로 교체.
sns-draft.md:4 [ko/KO-06/warn] '중요한 역할을 합' -> 거창한 교과서 서론 또는 공허한 중요성 강조.
sns-draft.md:4 [ko/KO-09/info] '실제로,' -> 짧은 부사 뒤 영어식 쉼표 남용.
sns-draft.md:9 [ko/GENRE-SNS-01/warn] '댓글로 경험을 나눠 주세요' -> Copy-paste CTA cliché; keep engagement by replacing it with a specific question tied to the post.
sns-draft.md:9 [ko/KO-03/warn] '결론적으로' -> 서두 예고·결말 요약·어시스턴트 상투구.
Summary: 5 warn, 1 info across 1 file(s).
```

[`rules/ko.md`](../../rules/ko.md)와 [`genres/sns.md`](../../genres/sns.md)를 적용해 다듬은 결과 (`sns-final.md`):

```text
매주 하던 정기 회의 4개를 비동기 문서로 바꿨더니 1인당 주 3시간이 남았습니다.

규칙은 세 가지만 뒀습니다. 안건이 없으면 회의를 열지 않고, 결정 사항은 5줄 문서에 남기며, 추가 질문은 그 문서 스레드에서 끝냅니다.

회의를 줄이자 의사결정 속도도 바로 빨라졌습니다. 다른 팀은 정기 회의 정리할 때 어떤 회의부터 없애셨는지 궁금합니다.
```

변경 이유: 과장된 서두(`솔직히 말씀드릴게요. 🚀`), 이모지 불릿 벽, 번역투·교과서 표현(`에 있어서`, `중요한 역할을 합`, `결론적으로`)을 걷어내고, 독자 참여를 지우는 대신 상투적 댓글 유도(`댓글로 경험을 나눠 주세요!`)를 글 주제에 맞는 구체적 질문으로 바꿨습니다.

수정 후 검증:

```text
$ humanize-check scan --lang ko --genre sns --strict sns-final.md
PASS: 0 findings across 1 file(s).

$ humanize-check fidelity sns-draft.md sns-final.md
PASS: fidelity invariants preserved.
```

### 3. 제안서·슬라이드 (`--genre deck`)

수정 전:

```text
제목: API 응답 지연 개선 제안: 엣지 캐시 도입 기대 효과
본문: 피크 시간대 상품 목록 요청의 38%가 800ms를 넘기는 구조적 한계가 존재합니다. 본 제안은 읽기 전용 트래픽 비중 64%에 엣지 캐시를 심리스하게 도입하여 운영 효율을 극대화하는 솔루션을 제공합니다.
각주: 참고: 위 수치는 30일 스테이징 표본 기준이며 운영 확정 수치가 아닙니다. 2주 적용 일정은 인프라 준비 상황에 따라 변동될 수 있습니다.
```

수정 후:

```text
제목: 피크 시간대 상품 목록 요청 38%가 800ms를 넘깁니다. 엣지 캐시로 읽기 전용 트래픽 64%를 처리합니다.
본문: 피크 시간대 목록 조회가 느려지면 결제 화면까지 같이 지연됩니다. 읽기 전용 응답을 엣지에서 캐시하면 응답 중앙값을 120ms 아래로 낮출 수 있습니다.
각주: 30일 스테이징 표본 · 표준 적용 2주.
```

변경 이유: 콜론 부제형 제목을 한눈에 읽히는 결론 문장으로 바꾸고, B2B 상투어(`구조적 한계가 존재합니다`, `심리스하게`, `극대화하는 솔루션을 제공`)와 방어적 면책 문구(`운영 확정 수치가 아닙니다`, `상황에 따라 변동될 수 있습니다`)를 간결한 사실 각주 한 줄로 압축했습니다.

나머지 8개 언어의 3개 장르별 원어민 예시는 맨 위 언어 링크의 각 번역 README에서 확인할 수 있습니다.

## 지원 장르 (`--genre`)

| 장르 | 가이드 | 살리는 목적 | 걷어내는 AI 티 |
| --- | --- | --- | --- |
| `ui` | [genres/ui.md](../../genres/ui.md) | 짧은 레이블, 명확한 다음 행동 | 영어 직역 UI 표현, 과공손 오류 문구, 응원조 빈 화면 문구 |
| `sns` | [genres/sns.md](../../genres/sns.md) | 대화체 호흡, 맥락에 맞는 질문 | 과장된 서두, 이모지 불릿 벽, 가짜 대조, 복사·붙여넣기식 댓글 유도 |
| `deck` | [genres/deck.md](../../genres/deck.md) | 한눈에 잡히는 주장, 사실 기반 범위 주석 | 콜론 부제 제목, 변명조 면책 문구, 공허한 B2B 유행어 |
| `blog` | [genres/blog.md](../../genres/blog.md) | 필자 목소리, 온전한 논리와 측정치 | 교과서 서론, 무생물 주어, 억지 요약 문단 |
| `email` | [genres/email.md](../../genres/email.md) | 정중한 어조, 분명한 요청과 기한 | 상투적 첫인사(`바쁘신 와중에 연락드립니다`), 과공손 맺음말 |
| `report` | [genres/report.md](../../genres/report.md) | 두괄식 결론(BLUF), 담당자와 일정 | 모호한 평가 문구(`전반적으로 긍정적인 성과`), 수동태 책임 회피 |
| `docs` | [genres/docs.md](../../genres/docs.md) | 정확한 명령어, 기본값, 제약 사항 | 마케팅 형용사(`강력하고 직관적인`), 동기부여 서론 |

## 구성 파일

- [`SKILL.md`](../../SKILL.md): 공통 보존 규칙(숫자 임의 생성 금지, 코드 펜스·Markdown front matter·URL·각주·JSON 키 유지)과 9개 언어 × 7개 장르 라우팅 정의.
- [`rules/patterns.json`](../../rules/patterns.json): Python과 Rust가 동일하게 읽는 **83개 정규식 규칙**(장르별 규칙 8개를 포함한 공통 11개 + 9개 언어별 72개)의 단일 원본.
- [`rules/<lang>.md`](../../rules/ko.md) & [`genres/<genre>.md`](../../genres/ui.md): 각 언어와 문서 장르별 원어민 윤문 가이드.
- [`scripts/check_humanize.py`](../../scripts/check_humanize.py): 외부 패키지 없이 Python 3 표준 라이브러리만으로 바로 실행하는 기본 검사기.
- `cli/` (`humanize-check`): 컴파일 시 `rules/patterns.json`을 내장하는 독립 실행형 Rust CLI (`regex`, `serde`, `serde_json`만 의존). CI에서 Python 출력과 동등성을 검증합니다.
- `install.sh`: 스킬(`SKILL.md`, `rules/`, `genres/`, `scripts/`)을 `~/.agents/skills/humanize-multilingual`에 설치하고 감지된 에이전트 스킬 디렉터리에 심볼릭 링크를 연결합니다(`--uninstall`로 깔끔하게 제거).

## 빠른 시작

### 1. 에이전트 스킬 설치 (Python 3만으로 즉시 실행)

```bash
git clone https://github.com/zzunkie/humanize-multilingual.git
cd humanize-multilingual
./install.sh
```

설치 후 코딩 에이전트에게 `humanize-multilingual` 스킬로 문서를 다듬어 달라고 요청하거나, Python 검사기를 직접 실행합니다.

```bash
# 언어와 장르를 지정해 파일 또는 디렉터리 검사
python3 scripts/check_humanize.py scan --lang ko --genre sns post.md
python3 scripts/check_humanize.py scan --lang auto --genre ui i18n/

# 윤문 전후 보존 항목 검증
python3 scripts/check_humanize.py fidelity original.md rewritten.md
```

### 2. 선택 사항: 독립 실행형 Rust CLI (`humanize-check`) 설치

```bash
cargo install --path cli
```

Python 스크립트와 동일한 플래그(`--lang`, `--genre`, `--json`, `--strict`, `--patterns`)를 지원합니다.

```bash
humanize-check scan --lang ko --genre deck slides.md
humanize-check scan --lang auto --genre docs docs/
humanize-check fidelity original.md rewritten.md
```

### 3. 선택 사항: 내 문체 추가

`~/.agents/skills/humanize-multilingual/personal/`에 자신의 문체 규칙을 넣습니다. 스킬은 기본 가이드를 읽은 뒤 `<언어 코드>.md`(예: `ko.md`)를 읽고, `patterns.json`으로 한 번 더 검사합니다. 형식은 [`rules/patterns.json`](../../rules/patterns.json)과 같습니다. 다시 설치하거나 `--uninstall`을 실행해도 이 폴더는 남으며 Git에도 올라가지 않습니다.

## 지원 언어 (`--lang`)

공통 규칙 11개(기본 3개 + 장르별 8개)와 언어별 규칙 72개를 합쳐 총 **83개 규칙**이 [`rules/patterns.json`](../../rules/patterns.json)에 정의되어 있습니다.

| 언어 | 코드 | 번역 README | 규칙 가이드 | 규칙 수 | 주요 점검 항목 |
| --- | --- | --- | --- | --- | --- |
| English | `en` | [README.md](../../README.md) | [rules/en.md](../../rules/en.md) | 8 | 과장 동사, 계사 회피, 담화 표지, 모호한 권위 인용, 분사구문 꼬리 |
| 한국어 | `ko` | [한국어](README.ko.md) | [rules/ko.md](../../rules/ko.md) | 17 | `~에 있어서` 번역투, 무생물 주어, 이중 피동, 교과서 서론, 대조 공식 |
| 日本語 | `ja` | [日本語](README.ja.md) | [rules/ja.md](../../rules/ja.md) | 8 | 모호한 어미(`ではないでしょうか`), `静かに無視` 직역, `〜することができます`, 과도한 `あなた` |
| 简体中文 | `zh-Hans` | [简体中文](README.zh-Hans.md) | [rules/zh-Hans.md](../../rules/zh-Hans.md) | 7 | `不是……而是……`, 가짜 구어체 서두, 유행어(`底层逻辑`/`抓手`), `进行+动词`, `在当地` |
| 繁體中文 (대만) | `zh-Hant` | [繁體中文](README.zh-Hant.md) | [rules/zh-Hant.md](../../rules/zh-Hant.md) | 5 | AI 상투어 및 대만 표준 기술 용어 29종 검사(`代碼`→`程式碼`, `緩存`→`快取` 등) |
| Español | `es` | [Español](README.es.md) | [rules/es.md](../../rules/es.md) | 7 | 영어 직역(`APIs`, `sumérgete`, `desbloquear potencial`), 거짓 이분법, 후치 분사 |
| Deutsch | `de` | [Deutsch](README.de.md) | [rules/de.md](../../rules/de.md) | 6 | `nahtlos`/`Wandteppich`/`facettenreich`, 거창한 서두, 과도한 명사화 |
| Français | `fr` | [Français](README.fr.md) | [rules/fr.md](../../rules/fr.md) | 7 | `faire du sens`, `adresser un problème`, `pierre angulaire`, 논술식 서론, 이항 대조 |
| Português (BR) | `pt-BR` | [Português (BR)](README.pt-BR.md) | [rules/pt-BR.md](../../rules/pt-BR.md) | 7 | `divisor de águas`/`mergulhar`, PT-PT 혼입(`ficheiro`/`utilizador`/`ecrã`), 후치 분사 |

## 테스트

```bash
cargo test --manifest-path cli/Cargo.toml
cargo build --manifest-path cli/Cargo.toml
python3 -m unittest discover -s tests -v
```

`cli/target/debug/humanize-check`가 빌드된 상태에서는 `tests/test_checker.py`가 Python 단위 테스트와 함께 모든 `--genre` 필터를 포함한 Python-Rust 출력 동등성 테스트를 실행합니다.

## 크레딧 및 라이선스

이 저장소의 규칙 파일, 장르 가이드, 스크립트, Rust 코드, 테스트는 모두 새로 작성했습니다. 참고한 오픈소스 단일 언어 프로젝트와 각 언어권 문체 논의는 [CREDITS.md](../../CREDITS.md)에 정리했습니다.

[MIT License](../../LICENSE)로 배포합니다.
