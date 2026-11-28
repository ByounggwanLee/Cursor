# 01-03. Markdown 개발 표준 설명서

목차: [Contents.md](Contents.md)

이 문서는 이 저장소에서 **개발 표준·가이드·이력·PR 설명**을 Markdown으로 작성할 때의 문법과 규칙을 정리한다.
예시는 “이렇게 쓰면” → “이렇게 보인다/이렇게 쓰라는 뜻” 순으로 적었다.

관련 문서: [01-01. 개발 표준](01-01-CURSOR_DEVELOPMENT_STANDARD.md), [01-02. 에이전트 가이드](01-02-CURSOR_AGENT_GUIDE.md), [Dictionary.md](Dictionary.md), [Contents.md](Contents.md)

---

## 1. 왜 Markdown인가

| 이유 | 설명 |
| --- | --- |
| Git과 잘 맞음 | 텍스트라 diff·리뷰·충돌 해결이 쉽다 |
| 도구 독립 | Cursor, GitHub, IDE 미리보기에서 동일하게 읽힌다 |
| 구조가 드러남 | 제목·목록·표로 표준을 계층화하기 좋다 |
| 코드와 공존 | 코드 블록·인라인 코드로 명령·경로를 정확히 적을 수 있다 |

이 저장소의 `docs/`, `Prompt.md`, Rule(`.mdc` 본문), Skill(`SKILL.md`)이 Markdown(또는 Markdown 호환)을 쓴다.

## 2. 이 저장소 문서 규칙

### 2.1 파일·번호

- 가이드 문서는 `docs/` 아래 `대분류-소분류-이름.md` 형식이다. 예: `01-03-MARKDOWN_GUIDE.md`
- 목차는 [Contents.md](Contents.md)에 **2 Depth**로 링크한다.
- 새 문서를 만들면 Contents와 관련 문서의 상호 링크를 같이 고친다.

### 2.2 문서 머리

모든 `docs/` 가이드는 아래를 권장한다.

```markdown
# 01-03. 문서 제목

목차: [Contents.md](Contents.md)

한두 문장으로 이 문서의 목적과 범위를 적는다.
```

### 2.3 제목 계층

| 레벨 | 쓰임 | 예 |
| --- | --- | --- |
| `#` H1 | 문서당 **하나**. 문서 제목 | `# 01-03. Markdown …` |
| `##` H2 | 장(챕터) | `## 3. 제목` |
| `###` H3 | 절 | `### 3.1 강조` |
| `####` H4 | 필요할 때만. 그 이하는 피한다 | — |

제목을 건너뛰지 않는다. `##` 다음에 바로 `####`를 쓰지 않는다.

### 2.4 문장·용어

- 한글 본문, 코드·명령·파일명은 원문 그대로.
- 같은 개념은 한 단어로 통일한다. 예: `에이전트`, `Hook`, `Rule`.
- 링크 텍스트는 목적지 제목이나 파일명을 쓴다. “여기”, “링크”만 쓰지 않는다.

---

## 3. 기본 문법과 예시

### 3.1 단락과 줄바꿈

빈 줄이 단락을 나눈다. 한 줄만 바꿔도 미리보기에서는 이어질 수 있다.

```markdown
첫 번째 단락이다.

두 번째 단락이다.
```

강제 줄바꿈이 필요하면 줄 끝에 공백 두 칸을 넣거나, 목록·코드 블록으로 구조를 나눈다. 표준 문서에서는 **단락을 짧게** 쓰고 줄바꿈 트릭에 의존하지 않는다.

### 3.2 강조

```markdown
보통 텍스트
*기울임* 또는 _기울임_
**굵게** 또는 __굵게__
**_굵은 기울임_**
~~취소선~~
```

렌더 예:

- *기울임*
- **굵게**
- ~~취소선~~

표준 문서에서는 중요 용어만 `**굵게**`로 표시한다. 문장 전체를 굵게 쓰지 않는다.

### 3.3 인라인 코드

경로, 명령, 식별자, 설정 키는 백틱(`` ` ``)으로 감싼다.

```markdown
`Prompt.md`에 한 행을 추가한다.
명령은 `npm run dev`다.
패키지는 `com.daniel`이다.
```

렌더 예: `Prompt.md`, `npm run dev`, `com.daniel`

### 3.4 코드 블록 (펜스)

언어 태그를 붙인다. 복사해 실행할 수 있게 프롬프트 문자(`$`, `PS>`)는 넣지 않는다.

````markdown
```bash
cd frontend
npm run build
```

```powershell
.\gradlew.bat bootJar
```

```java
public record UserResponse(Long id, String email) {}
```

```text
변경 파일:
변경 목적:
```
````

렌더 예:

```bash
cd frontend
npm run build
```

언어를 모를 때만 `text`를 쓴다. 비밀번호·토큰·실제 시크릿은 예시에 넣지 않는다.

### 3.5 목록

**순서 없는 목록**

```markdown
- Rule
- Skill
- Hook
  - shell_guard
  - secret_guard
```

렌더 예:

- Rule
- Skill
- Hook
  - shell_guard
  - secret_guard

**순서 있는 목록**

```markdown
1. 조사
2. 영향 분석
3. 구현
4. 보고
```

렌더 예:

1. 조사
2. 영향 분석
3. 구현
4. 보고

중첩은 스페이스 2칸(또는 4칸)으로 통일한다. 문서 하나 안에서는 들여쓰기를 섞지 않는다.

**체크리스트**

```markdown
- [ ] JDK 21 설치
- [x] Git 설치
```

렌더 예:

- [ ] JDK 21 설치
- [x] Git 설치

설치·완료 확인 장에서 사용한다.

### 3.6 인용

주의·아키텍트 노트·정책 경고에 쓴다.

```markdown
> 운영 배포는 승인 없이 실행하지 않는다.
>
> 롤백 방법이 없으면 배포하지 않는다.
```

렌더 예:

> 운영 배포는 승인 없이 실행하지 않는다.
>
> 롤백 방법이 없으면 배포하지 않는다.

### 3.7 구분선

```markdown
위 절.

---

아래 절.
```

큰 주제 전환에만 쓴다. 매 절마다 넣지 않는다.

### 3.8 링크

**같은 docs 폴더**

```markdown
[01-02. 에이전트 가이드](01-02-CURSOR_AGENT_GUIDE.md)
[목차](Contents.md)
```

**저장소 루트에서 docs로**

```markdown
[문서 목차](docs/Contents.md)
```

**외부**

```markdown
[python.org](https://www.python.org/)
```

**권장**

| 할 것 | 하지 말 것 |
| --- | --- |
| 클릭 가능한 상대 경로 | 경로만 텍스트로 나열하고 링크 없음 |
| 존재하는 파일명 | 옛 파일명(`INSTALL_WINDOWS.md` 등) |
| 제목이 드러나는 앵커 텍스트 | `[클릭](...)` |

### 3.9 이미지

```markdown
![대안 텍스트](images/architecture.png)
```

- 대안 텍스트는 이미지가 안 보일 때 읽히는 설명이다.
- 시크릿·개인정보가 보이는 스크린샷은 올리지 않는다.
- 큰 바이너리는 승인·용량 정책을 확인한다. 가능하면 다이어그램은 Mermaid(3.12)를 우선한다.

### 3.10 표

이 저장소 표준·가이드에서 **비교·체크·옵션**에 가장 많이 쓴다.

```markdown
| 항목 | 기준 | 비고 |
| --- | --- | --- |
| JDK | 21 | Temurin 권장 |
| Node | LTS | 20+ |
| Python | 3.10+ | Hook 최소 |
```

렌더 예:

| 항목 | 기준 | 비고 |
| --- | --- | --- |
| JDK | 21 | Temurin 권장 |
| Node | LTS | 20+ |
| Python | 3.10+ | Hook 최소 |

규칙:

- 헤더 다음 구분 줄 `| --- | --- |`이 필요하다.
- 셀 안에 `|`가 필요하면 `\|` 또는 코드를 쓴다.
- 표 안에서 복잡한 코드 블록은 넣지 말고, 표 밖으로 뺀다.
- 정렬은 `|:---|`, `|---:|`, `|:---:|`를 쓸 수 있으나, 팀 문서에서는 기본 좌측으로 통일해도 된다.

### 3.11 이스케이프

Markdown 특수문자를 그대로 보이게 할 때 `\`를 붙인다.

```markdown
\*이건 기울임이 아니다\*
`코드 안의 *별표*는 그대로인 경우가 많다`
```

---

## 4. 확장 문법 (GitHub / Cursor 미리보기)

환경에 따라 동작한다. GitHub·Cursor에서 쓰는 것을 전제로 한다.

### 4.1 작업 목록 (Task list)

```markdown
- [ ] 문서 작성
- [ ] 리뷰
- [x] 초안
```

### 4.2 접기 (Details) — 긴 로그

GitHub 등에서:

````markdown
<details>
<summary>전체 로그 펼치기</summary>

```text
error line 1
error line 2
```

</details>
````

표준 본문에는 핵심만 두고, 긴 부록에만 쓴다.

### 4.3 주석 (본문에 안 보임)

HTML 주석은 미리보기에서 숨겨질 수 있다. **정책·필수 정보는 주석에만 두지 않는다.**

```markdown
<!-- 작성자 메모: 다음 개정 때 07장 링크 점검 -->
```

### 4.4 Mermaid 다이어그램

지원하는 뷰어에서 그림으로 렌더된다.

````markdown
```mermaid
flowchart LR
  A[개발자] --> B[Cursor 에이전트]
  B --> C[Rule / Skill]
  B --> D[Hook]
  D --> E[허용 / 차단]
```
````

예시 렌더 구조:

```mermaid
flowchart LR
  A[개발자] --> B[Cursor 에이전트]
  B --> C[Rule / Skill]
  B --> D[Hook]
  D --> E[허용 / 차단]
```

시퀀스가 필요하면:

````markdown
```mermaid
sequenceDiagram
  participant Dev as 개발자
  participant Agent as 에이전트
  participant Hook as Hook
  Dev->>Agent: 작업 요청
  Agent->>Hook: 명령 실행 시도
  Hook-->>Agent: allow / deny
```
````

---

## 5. 문서 유형별 템플릿

### 5.1 설치·설정 가이드

```markdown
# NN-NN. 제목 (Windows|macOS)

목차: [Contents.md](Contents.md)

한 줄 목적.
선행 문서 링크.

## 0. 전체 순서
## 1. 이미 갖춰야 할 것
## 2. … 설치
## N. 문제 해결
## N+1. 완료 체크리스트
```

### 5.2 실행·디버깅 매뉴얼

```markdown
# NN-NN. 제목

목차: [Contents.md](Contents.md)

## 0. 사전 확인
## 1. 실행 방법
## 2. launch.json
## 3. 디버깅
## 4. 시나리오
## 5. 문제 해결
## 6. 완료 체크리스트
```

### 5.3 Prompt / 이력 표

`Prompt.md` 형식은 Rule `00-common`과 동일하게 유지한다.

```markdown
## YYYY-MM-DD

| 요청시간 | 요청내용 | 결과물 | 비고 |
| --- | --- | --- | --- |
| 17:43 | 요청 요약 | `경로` | 한 줄 |
```

열 이름과 순서를 바꾸지 않는다.

### 5.4 PR 본문 (발췌)

```markdown
## 요약
- 무엇을 왜 바꿨는지

## 변경 파일
- 경로: 역할

## 테스트
- 실행한 명령과 결과

## AI 사용
- AI가 작성·수정한 범위
```

---

## 6. 좋은 예 / 나쁜 예

### 6.1 명령

````markdown
<!-- 좋음 -->
```bash
./gradlew test
```

<!-- 나쁨: 프롬프트·설명이 명령과 섞임 -->
```bash
$ ./gradlew test   # 이렇게 치면 됩니다
```
````

### 6.2 링크

```markdown
<!-- 좋음 -->
자세한 절차는 [07-01. Python 설치 (Windows)](07-01-PYTHON_SETUP_WINDOWS.md)를 본다.

<!-- 나쁨 -->
자세한 절차는 여기 참고.
```

### 6.3 표 vs 긴 문장

```markdown
<!-- 좋음: 표로 비교 -->
| OS | 설치 |
| --- | --- |
| Windows | `winget install ...` |
| macOS | `brew install ...` |

<!-- 나쁨: 한 줄에 OS별 명령이 모두 섞임 -->
Windows는 winget으로 하고 Mac은 brew로 하고 경로는 ...
```

### 6.4 시크릿

```markdown
<!-- 좋음 -->
`API_KEY`는 환경 변수로 주입한다. 예시 값은 넣지 않는다.

<!-- 나쁨 -->
API_KEY=sk-live-실제키...
```

---

## 7. Cursor에서 Markdown 작성·미리보기

| 동작 | Windows | macOS |
| --- | --- | --- |
| 미리보기 열기 | `Ctrl+Shift+V` | `Cmd+Shift+V` |
| 옆 미리보기 | `Ctrl+K` 후 `V` | `Cmd+K` 후 `V` |
| 명령 팔레트 | `Ctrl+Shift+P` → `Markdown: Open Preview` | 동일 |

권장 확장(선택):

| 확장 검색어 | 용도 |
| --- | --- |
| Markdown All in One | 목차·단축키·목록 편집 |
| markdownlint | 스타일·깨진 링크 검사 |
| Mermaid | 다이어그램 미리보기 |

확장도 Open VSX에 있을 수 있다. 없으면 미리보기 기본 기능만으로도 작성 가능하다.

---

## 8. markdownlint·품질 체크 (권장)

팀에서 lint를 쓰면 아래를 기준으로 맞춘다.

| 항목 | 권장 |
| --- | --- |
| MD001 | 제목 레벨을 건너뛰지 않는다 |
| MD022 | 제목 위아래 빈 줄 |
| MD031 | 코드 펜스 위아래 빈 줄 |
| MD040 | 코드 펜스에 언어 태그 |
| MD013 | 줄 길이 제한은 팀 합의. 표·URL은 예외 가능 |

로컬에서 쓸 때 예(도구가 있을 때만):

```bash
npx --yes markdownlint-cli2 "docs/**/*.md"
```

신규 도구 도입은 `00-common` 승인 기준을 따른다.

---

## 9. 전체 미니 샘플 문서

아래는 짧은 가이드 한 편의 골격이다.

````markdown
# 99-99. 샘플 가이드

목차: [Contents.md](Contents.md)

이 문서는 샘플이다. 실제 번호는 Contents 규칙을 따른다.

## 1. 목적

에이전트와 사람이 같은 체크리스트를 보게 한다.

## 2. 절차

1. 저장소를 연다.
2. 아래 명령을 실행한다.

```bash
python --version
```

3. 결과를 표에 남긴다.

| 항목 | 결과 |
| --- | --- |
| Python | 3.12.x |

## 3. 주의

> 시크릿은 커밋하지 않는다.

## 4. 완료 체크리스트

- [ ] 명령을 실행했다
- [ ] Contents에 링크했다
````

---

## 10. 완료 체크리스트 (이 표준을 따를 때)

- [ ] H1은 문서에 하나, 번호·제목이 Contents와 일치한다
- [ ] 상단에 `목차: [Contents.md](Contents.md)`가 있다
- [ ] 제목 레벨이 건너뛰지 않는다
- [ ] 명령·경로는 인라인 코드 또는 언어 태그 있는 펜스를 쓴다
- [ ] 문서 간 이동은 클릭 가능한 상대 링크다
- [ ] 표·목록·체크리스트로 절차를 구조화했다
- [ ] 시크릿·개인정보가 본문·스크린샷에 없다
- [ ] 새 문서면 Contents(2 Depth)와 관련 링크를 갱신했다

---

## 11. 참고

| 문서 | 내용 |
| --- | --- |
| [Contents.md](Contents.md) | 전체 목차 |
| [01-01](01-01-CURSOR_DEVELOPMENT_STANDARD.md) | Cursor 개발 표준 구성 |
| [01-02](01-02-CURSOR_AGENT_GUIDE.md) | 에이전트 사용법 |
| CommonMark | https://commonmark.org/ |
| GitHub Flavored Markdown | https://github.github.com/gfm/ |
