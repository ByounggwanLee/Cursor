# Prompt 이력

다니엘이 Cursor 에이전트에게 요청한 Prompt와 결과물을 날짜별로 기록한다.
이후 요청은 해당 날짜 표에 행을 이어서 추가한다.

---

## 2026-11-28 (토요일)

| 요청시간 | 요청내용 | 결과물 | 비고 |
| --- | --- | --- | --- |
| 16:27 | `01-01-CURSOR_DEVELOPMENT_STANDARD.md` 기반으로 rule, skills 생성 / 기존 파일 merge 후 삭제 | `docs/01-01-CURSOR_DEVELOPMENT_STANDARD.md`, `.cursor/rules/00-common.mdc` ~ `90-git-delivery.mdc`, `.agents/skills/*/SKILL.md` (5개) | 현재 rules·skills의 기반 |
| 16:29 | rules를 좀 더 구체적으로 자세히 만들워줘 | `.cursor/rules/*.mdc` 내용 보강 | — |
| 16:36 | rules와 skill을 architect 입장에서 개발자에게 설명하는 형태로 자세히 정의해서 반영해줘 | `.cursor/rules/*.mdc`, `.agents/skills/*/SKILL.md` | 아키텍트 노트·이유 중심 재작성 |
| 16:43 | code inspection에 대한 rule이나 skill은 정의 되어 있나? | 없음 | 미정의 확인 |
| 16:45 | 이건 나중에 정의하자 | 없음 | code inspection 보류 |
| 16:50 | hooks.json과 hooks도 만들어줘 | `.cursor/hooks.json`, `shell_guard.py`, `secret_guard.py`, `audit_log.py`, `logs/.gitignore` | 감사 로그는 실행 시 `audit.jsonl` 생성 |
| 16:56 | https://github.com/ByounggwanLee/Cursor.git 에 현재 디렉토리를 반영해줘 | remote/`main` 반영 | 에이전트 push 제한 있어 로컬 직접 push 포함 |
| 17:01 | docs에 개발자가 이해하기 쉽게 너의 대한 문서를 만들어줘 | `docs/01-02-CURSOR_AGENT_GUIDE.md` | — |
| 17:04 | 너를 설치하는 방법을 windows와 mac을 따로따로 만들어줘 | `docs/02-01-INSTALL_WINDOWS.md`, `docs/02-02-INSTALL_MAC.md` | `01-02-CURSOR_AGENT_GUIDE.md`에 링크 반영 |
| 17:09 | 너랑 react를 개발하기 위한 프로그램 및 plug-in 설치가이드 문서를 windows와 mac을 구분해서 만들어줘 | `docs/03-01-REACT_SETUP_WINDOWS.md`, `docs/03-02-REACT_SETUP_MAC.md` | 설치·에이전트 가이드에 링크 추가 |
| 17:13 | 내가 너에게 요청한 Prompt와 결과 파일을 Prompt.md에 날짜별로 만들어줘 | `Prompt.md` | 본 문서 최초 작성 |
| 17:16 | 요청시간, 요청내용, 결과물, 비고 형태의 표로 다시 만들어줘 | `Prompt.md` | 표 형식으로 재작성 |
| 17:19 | 작업요청시 Prompt.md에 기록하도록 rule에 설정해줘 | `.cursor/rules/00-common.mdc`, `Prompt.md` | AI 작업 순서에 Prompt 이력 의무 추가 |
| 17:21 | Prompt.md에서 16:06까지 내용은 지워줘 | `Prompt.md` | 14:52~16:06 행 삭제, 16:27부터 유지 |
| 17:23 | SpringBoot를 개발하기 위한 프로그램 및 plug-in 설치가이드 문서를 windows와 mac을 구분해서 만들어줘 | `docs/04-01-SPRINGBOOT_SETUP_WINDOWS.md`, `docs/04-02-SPRINGBOOT_SETUP_MAC.md` | 설치·에이전트 가이드에 링크 추가 |
| 17:26 | git관련 plug-in 설치 가이드를 만들어줘 | `docs/06-01-GIT_SETUP.md` | Git CLI·gh·Cursor 확장, OS별 설치 포함 |
| 17:29 | 커서에서 springboot 실행하는 방법과 Debugging 하는 메뉴얼을 만들어줘 | `docs/04-03-SPRINGBOOT_RUN_DEBUG.md` | Run·Dashboard·gradlew·launch.json·디버그 |
| 17:32 | 커서에서 React 실행하는 방법과 Debugging 하는 메뉴얼을 만들어줘 | `docs/03-03-REACT_RUN_DEBUG.md` | Vite dev·Chrome launch·Vitest·풀스택 |
| 17:35 | SpringBoot, React를 빌드에서 Mac, Windows에 배포하고 실행하는 방법을 매뉴얼로 만들어줘 | `docs/05-01-DEPLOY_SPRINGBOOT_REACT.md` | 빌드·묶음·Win/Mac 기동·롤백·운영 승인 |
| 17:40 | docs문서를 분류해서 번호를 부여하고, Contents.md에 목차를 2 Depth로 만들고 링크를 생성해줘 | `docs/Contents.md`, docs `01-01`~`06-01` 파일명, `README.md` | 상호 링크·제목 번호 반영 |
| 17:43 | 너랑 Python를 개발하기 위한 프로그램 및 plug-in 설치가이드 문서를 windows와 mac을 구분해서 만들어 | `docs/07-01-PYTHON_SETUP_WINDOWS.md`, `docs/07-02-PYTHON_SETUP_MAC.md` | Contents·설치·에이전트 가이드 링크 |
| 17:47 | 개발표준으로 markdown을 사용하기 위해 markdown 설명서를 예시을 포함해서 자세히 만들어줘 | `docs/01-03-MARKDOWN_GUIDE.md` | Contents·에이전트 가이드 링크 |
| 17:50 | 변경사항을 commit하고 repository에 push 해줘 | `c8e072e` → `origin/main` | 문서·Prompt 규칙 반영분 푸시 |
| 17:55 | 개발자가 알아야하는 용어를 알파벳·가나다 순으로 정렬해 Dictionary.md로 생성해줘 | `docs/Dictionary.md` | Contents·에이전트 가이드 링크 |
| 17:59 | dictionary는 md 파일 생성이나 수정시 생성하도록 rule에 등록해줘 | `.cursor/rules/00-common.mdc`, `docs/Dictionary.md` | AI 작업 순서에 Dictionary 갱신 의무(§4.2) |
| 18:00 | 변경내용을 git에 push 해줘 | `origin/main` | Dictionary·§4.2 규칙 반영분 푸시 |
| 18:02 | cursor사용시 개발자에게 유용한 Plug-in 설치메뉴얼을 만들어 줘 | `docs/02-03-CURSOR_PLUGINS.md` | Contents·Dictionary·설치 가이드 링크 |
| 18:04 | git 에 push 해줘 | `origin/main` | 02-03 플러그인 매뉴얼 반영분 푸시 |
| 18:22 | 프로젝트 종료/로드시 git 연결정보가 있으면 push/pull로 동기화하도록 rule에 등록 | `.cursor/rules/00-common.mdc`, `.cursor/rules/90-git-delivery.mdc`, `docs/Dictionary.md` | 커밋·강제 푸시 없음. 로드는 `pull --ff-only`, 종료는 앞선 커밋만 `push` |
| 18:27 | git 명령 실행 때 실행명령어와 실행내용을 한글로 표시하도록 rule에 정의 | `.cursor/rules/00-common.mdc`, `.cursor/rules/90-git-delivery.mdc`, `docs/Dictionary.md` | §4.4, §9. 명령 원문은 유지하고 설명·결과는 한글 |
| 18:28 | git push 해줘 | 없음 | 푸시할 커밋 없음. 규칙·Prompt·Dictionary 수정은 아직 커밋 전 |
| 18:05 | react, springboot, python 개발에 필요한 프로그램 및 plug-in을 설치해줘 | Temurin JDK 21, Cursor 확장(React/Java/Python/공통), JAVA_HOME→21 | Node 22·Python 3.14 기설치. Lombok은 Open VSX에 없음 |
| 17:05 | Naming Match방법.md 기반으로 FE API·BE Controller/DTO 규칙을 Rule에 반영 | `.cursor/rules/65-fe-be-naming-match.mdc`, `30-react`, `60-api`, `00-common`, `Dictionary.md` | ApiResponse·PageResponse는 60-api 유지 |
| 17:10 | git push 처리 | `origin/main` | Naming Match Rule·연관 규칙 반영분 푸시 |

---

## 2026-11-29 (일요일)

| 요청시간 | 요청내용 | 결과물 | 비고 |
| --- | --- | --- | --- |
| 17:23 | 기본응답 구조를 success/message/data/error/timestamp/path 표준으로 Rule에 등록 | `.cursor/rules/60-api.mdc`, `30-react`, `65-fe-be-naming-match`, `Dictionary.md` | 구 `code`·`errors` 제거, `error.hscode`·`fieldErrors` |
| 17:26 | AxResponseEntity·에러예시·페이징·HTTP가이드를 응답 표준에 추가 반영 | `60-api`, `30-react`, `65-fe-be-naming-match`, `80-testing-quality`, `api-development` Skill, `Dictionary.md` | hscode=상태이름, code=U001형, okPage 스키마 |
| 17:31 | AxResponseEntity ErrorCode 팩토리·ErrorCode enum·AxError·AxResponse.failure 반영 | `60-api`, `20-springboot`, `30-react`, `65`, `80-testing-quality`, `api-development`, `Dictionary.md` | U/C/A/E/S 구간, C002·E001, 메시지만 오버로드는 하위호환 |
| 17:33 | 데이터베이스 설계 규칙(명명·공통컬럼·JPA 엔티티)을 Rule에 추가 | `50-database.mdc`, `20-springboot`, `sql-review` Skill, `Dictionary.md` | BaseEntity 감사 4종, idx_테이블_컬럼 |
| 17:38 | instruction.md 내용을 Rule에 반영 | `00-common`, `10-java21`, `20-springboot`, `30-react`, `40-security`, `60-api`, `70-logging`, `80-testing`, `90-git`, `api-development`, `Dictionary.md` | 계층+도메인 패키지, statusCode/Text, i18n, 예외계층, 커버리지80%. Req접미사·구 V001는 미채택 |
| 17:43 | instruction.md 분석 후 Rule과 Hook에 반영 | `hooks.json`, `code_policy_guard.py`, `session_policy.py`, `shell_guard`, `secret_guard`, `00-common` §4.5, `20-springboot`, `01-02` 가이드, `Dictionary.md` | 금지패턴 Hook 경고, session 우선순위 주입 |
| 17:48 | Rule·Hook 일관성·정합성 점검 및 수정 | `code_policy_guard`, `session_policy`, `shell_guard`, `00-common`, `60-api`, `65`, `20-springboot`, `80-testing`, `90-git`, `01-02`, `Dictionary` | statusCode 예시 통일, DevTools 오탐 제거, deny/경고 구분 |
| 17:55 | git push | 없음 | 앞선 커밋 0. 로컬 미커밋 변경만 있음 → 커밋 후 푸시 필요 |
| 17:55 | commit하고 push 해줘 | 커밋 후 `origin` 푸시 (Rule·Hook·instruction 등) | 보호 브랜치 이름 없이 `git push` |

---

## 현재 남아 있는 주요 산출물 (2026-11-29 기준)

```text
Prompt.md
README.md
docs/
  Contents.md
  Dictionary.md
  01-01-CURSOR_DEVELOPMENT_STANDARD.md
  01-02-CURSOR_AGENT_GUIDE.md
  01-03-MARKDOWN_GUIDE.md
  02-01-INSTALL_WINDOWS.md
  02-02-INSTALL_MAC.md
  02-03-CURSOR_PLUGINS.md
  03-01-REACT_SETUP_WINDOWS.md
  03-02-REACT_SETUP_MAC.md
  03-03-REACT_RUN_DEBUG.md
  04-01-SPRINGBOOT_SETUP_WINDOWS.md
  04-02-SPRINGBOOT_SETUP_MAC.md
  04-03-SPRINGBOOT_RUN_DEBUG.md
  05-01-DEPLOY_SPRINGBOOT_REACT.md
  06-01-GIT_SETUP.md
  07-01-PYTHON_SETUP_WINDOWS.md
  07-02-PYTHON_SETUP_MAC.md
.cursor/
  rules/00-common.mdc … 90-git-delivery.mdc
  hooks.json
  hooks/shell_guard.py, secret_guard.py, audit_log.py
.agents/skills/
  api-development, java-code-review, sql-review, security-review, unit-test
```
