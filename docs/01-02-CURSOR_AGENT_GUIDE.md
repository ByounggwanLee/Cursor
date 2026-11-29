# 01-02. Cursor AI 에이전트 사용 가이드

목차: [Contents.md](Contents.md)

이 문서는 이 저장소에서 Cursor AI 에이전트와 함께 개발하는 개발자를 위한 안내서다.
에이전트가 어떤 기준으로 일하는지, 무엇을 맡기면 되는지, 무엇은 사람이 직접 해야 하는지, 막혔을 때 어떻게 하는지를 설명한다.

조직 표준의 배경과 운영 원칙은 [01-01-CURSOR_DEVELOPMENT_STANDARD.md](01-01-CURSOR_DEVELOPMENT_STANDARD.md)를 본다. 이 문서는 그 표준을 실제로 쓰는 방법을 다룬다.
문서·가이드 작성 문법은 [01-03-MARKDOWN_GUIDE.md](01-03-MARKDOWN_GUIDE.md)를 본다.
문서에 나오는 용어는 [Dictionary.md](Dictionary.md)를 본다.

## 1. 한 줄 요약

에이전트는 **이 저장소의 Rule을 지키고, Skill의 절차로 일하고, Hook의 통제를 받는 동료 개발자**다.
코드를 빨리 써 주지만, 결과를 검토하고 병합하는 책임은 요청한 개발자에게 있다.

## 2. 에이전트는 무엇을 기준으로 일하는가

```text
요청
 │
 ▼
Cursor 에이전트
 ├── Rule   .cursor/rules/*.mdc          항상 또는 파일 종류에 따라 자동 적용되는 개발 기준
 ├── Skill  .agents/skills/*/SKILL.md    리뷰, API 개발, 테스트 같은 작업 절차
 └── Hook   .cursor/hooks.json           명령 실행과 파일 읽기를 검사하는 실행 통제
 │
 ▼
코드 변경과 보고
 │
 ▼
개발자 검토 → PR → CI 품질 게이트 → 병합
```

| 구성 | 역할 | 비유 | 강제력 |
| --- | --- | --- | --- |
| Rule | 지켜야 할 기준 | 코딩 표준 문서 | 에이전트가 따르는 지침 |
| Skill | 특정 작업의 절차 | 업무 매뉴얼 | 에이전트가 따르는 지침 |
| Hook | 위험한 실행 차단 | 출입 통제 | 실행 단계의 보조 통제 |
| CI | 빌드, 테스트, 보안 검사 | 최종 검수 | 병합 차단 |

Rule과 Skill은 에이전트의 행동 지침이지 보안 경계가 아니다. 최종 품질과 보안은 CI와 서버 권한으로 통제한다.

## 3. Rule: 에이전트가 지키는 기준

Rule은 따로 부를 필요가 없다. 작업 대상 파일에 맞춰 자동으로 적용된다.

| 파일 | 언제 적용되나 | 핵심 내용 |
| --- | --- | --- |
| `00-common.mdc` | 항상 | 기존 구조 유지, 이름 규칙, 작업 절차, 승인 없이 금지되는 변경 |
| `10-java21.mdc` | `*.java` | Java 21 정식 기능, Optional, Record, 예외, Virtual Thread |
| `20-springboot.mdc` | Java, `yml`, `properties` | 계층 책임, 생성자 주입, 트랜잭션, 검증, 설정, Feign |
| `30-react.mdc` | `ts`, `tsx`, `js`, `jsx`, `css` | 디렉터리, Hook, 타입, 상태, 공통 API 클라이언트 |
| `40-security.mdc` | 코드와 설정 | 인젝션, 비밀정보, 인증·인가, JWT, 파일 업로드 |
| `50-database.mdc` | Repository, Mapper, Entity, SQL | 바인딩, 인덱스, N+1, 잠금, 스키마 변경 |
| `60-api.mdc` | Controller, DTO | `/api/v1` 경로, 공통 응답, 오류 코드, 페이징, 하위 호환 |
| `70-logging-observability.mdc` | 코드, 로그 설정 | 로그 레벨, trace ID, 마스킹 |
| `80-testing-quality.mdc` | 테스트 | 테스트 종류, 정상·경계·예외, 완료 기준 |
| `90-git-delivery.mdc` | 전체 | 브랜치, 커밋 메시지, PR, 배포 승인 |

각 Rule 맨 아래에 **리뷰 체크리스트**가 있다. 에이전트가 만든 코드를 검토할 때 그대로 쓰면 된다.

## 4. 에이전트가 일하는 순서

에이전트는 구현보다 조사를 먼저 한다. 이 순서는 `00-common.mdc`에 정해져 있다.

1. 관련 소스, 공통 모듈, 기존 테스트를 읽는다.
2. 바꿀 파일과 영향 기능을 정리한다.
3. 요청이 표준이나 기존 코드와 충돌하면 구현 전에 알린다.
4. 승인된 범위만 수정한다.
5. 검증, 예외, 로그, 테스트를 같이 맞춘다.
6. 아래 형식으로 보고한다.

```text
변경 파일:
변경 목적:
주요 내용:
영향 기능:
테스트 결과:
추가 확인:
```

보고의 **테스트 결과**와 **추가 확인**을 꼭 읽는다. 실행하지 못한 테스트와 남은 위험이 여기에 적힌다.

## 5. 맡겨도 되는 일, 승인이 필요한 일, 사람이 할 일

| 구분 | 예 |
| --- | --- |
| 맡겨도 되는 일 | 기존 패턴을 따르는 API 추가, DTO와 검증, 단위 테스트 작성, 코드 리뷰, SQL 리뷰, 리팩터링 제안, 오류 원인 조사 |
| 승인 후 진행 | 의존성 추가·버전 변경, DB 스키마 변경, 기존 API 필드 변경, 인증·인가 정책 변경, 기존 테스트 삭제, 대규모 구조 변경 |
| 사람이 직접 | 운영 배포, 운영 데이터 변경, `main`·`develop` 푸시, 운영 설정 변경, 비밀정보 다루기 |

에이전트는 승인이 필요한 일을 만나면 멈추고 묻는다. "알아서 해"라고 해도 이 항목은 확인을 받는다.

## 6. 요청을 잘 하는 법

에이전트는 요청이 불명확하면 추측하지 않고 질문한다. 처음부터 아래 네 가지를 주면 왕복이 줄어든다.

| 항목 | 예 |
| --- | --- |
| 무엇을 | 사용자 가입 API |
| 어디에 | `user` 기능, 기존 `UserService` 사용 |
| 조건 | 이메일 중복이면 409, 비밀번호 8자 이상 |
| 범위 | 테스트까지, 스키마 변경 없이 |

```text
❌ 회원가입 만들어줘

✅ user 기능에 POST /api/v1/users 가입 API를 추가해줘.
   이메일이 이미 있으면 USER_ALREADY_EXISTS(409)를 반환하고,
   비밀번호는 8자 이상이어야 해. 스키마 변경 없이 기존 users 테이블을 쓰고,
   Service 단위 테스트와 Controller 검증 테스트까지 작성해줘.
```

작게 나눠서 요청한다. "API 계약 먼저 보여 줘 → 확인 → 구현" 순서가 가장 결과가 좋다.

## 7. Skill: 작업 절차 부르기

Skill은 반복되는 작업의 절차다. 요청 내용이 Skill 설명과 맞으면 에이전트가 알아서 쓰고, 채팅에서 `/`를 눌러 이름으로 직접 부를 수도 있다.

| Skill | 언제 | 결과물 | 요청 예 |
| --- | --- | --- | --- |
| `api-development` | API 추가·변경 | 계약, DTO, Service, 테스트, OpenAPI | `/api-development 주문 취소 API 추가` |
| `java-code-review` | Java 변경 리뷰 | 심각·보통·제안별 발견과 수정안 | `/java-code-review 현재 브랜치 변경 리뷰` |
| `sql-review` | SQL, Mapper, 쿼리, DDL 리뷰 | 위험, 근거, 수정 SQL | `/sql-review OrderMapper.xml 검색 쿼리` |
| `security-review` | 인증, 입력, 비밀정보 리뷰 | 위험도, 악용 조건, 수정안 | `/security-review 로그인과 토큰 재발급` |
| `unit-test` | 테스트 작성 | 케이스 표, 테스트 코드, 실행 결과 | `/unit-test UserService.createUser` |

리뷰 Skill은 코드를 직접 고치지 않는다. 결과를 보고 "1번, 3번 고쳐줘"처럼 다시 요청한다.

## 8. Hook: 막혔을 때 이해하기

Hook은 에이전트가 실행하는 명령과 읽는 파일을 검사한다. **개발자가 터미널에서 직접 실행하는 명령에는 적용되지 않는다.**

### 8.1 세션 시작 `session_policy.py`

채팅 세션이 시작되면 보안·예외·로깅·`AxResponseEntity`/`PageResponse` 등 instruction 우선순위가 컨텍스트에 주입된다.

### 8.2 명령 검사 `shell_guard.py`

| 결과 | 예 | 의미 |
| --- | --- | --- |
| 차단 | 강제 푸시, `main`·`develop` 푸시, `DROP TABLE`, 조건 없는 `DELETE`, kubectl·helm·terraform 변경, `curl ... \| bash`, `.env` 출력, 디스크·드라이브 전체 삭제 | 에이전트는 실행할 수 없다. 필요하면 승인 후 사람이 직접 실행한다 |
| 확인 | `git commit`, 일반 `git push`(브랜치 이름 없음), `git reset --hard`, 패키지 추가, 환경 변수 전체 출력, `gradle publish`, `docker compose up/down` | Cursor가 승인 창을 띄운다 |
| 허용 | 빌드, 테스트, 조회, `git push -u origin HEAD`(보호 브랜치 이름 미포함) | 그대로 실행된다. push는 ask에 걸릴 수 있다 |

### 8.3 파일 읽기 검사 `secret_guard.py`

`.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.jks`, `application-prod`/`application-staging`, SSH 키는 에이전트가 읽을 수 없다.
`.env.example`처럼 값이 없는 예시 파일은 읽을 수 있다.

### 8.4 코드 정책 `code_policy_guard.py`

파일 편집 후 instruction/Rule 금지 패턴을 검사한다. **차단(deny)이 아니라 경고**다. 위반 시 에이전트에 수정 안내를 넣고 audit에 남긴다. 같은 턴에서 고쳐야 한다.

| 검사 | 예 |
| --- | --- |
| 로깅 | `System.out` / `System.err`, `printStackTrace` |
| 패키지 | `dto.common` import |
| 주입 | 필드 `@Autowired` |
| 운영 | `application-prod`/`staging`의 DevTools (`build.gradle` optional 선언은 허용) |
| API 계층 | Controller의 `entity`·`client` import, Entity 반환 |

### 8.5 감사 로그 `audit_log.py`

에이전트가 실행한 명령과 수정한 파일이 `.cursor/hooks/logs/audit.jsonl`에 남는다. 비밀번호·토큰은 `****`로 가린다. 로그 폴더는 Git에 올라가지 않는다.

### 8.6 오탐이 났을 때

정상 명령·코드가 막히면 우회하지 말고 해당 Hook 스크립트 패턴을 PR로 수정한다. Hook은 보조 통제이고 CI·리뷰가 최종이다.

## 9. 에이전트 결과를 검토하는 법

에이전트가 만든 코드도 사람이 쓴 코드와 같은 기준으로 리뷰한다. 최소한 아래를 확인한다.

- [ ] 요청한 범위만 바뀌었다. 관련 없는 파일 수정이 없다
- [ ] 보고에 적힌 테스트를 실제로 실행했고 통과했다
- [ ] 해당 Rule의 리뷰 체크리스트를 통과한다
- [ ] 새 의존성, 스키마 변경, API 계약 변경이 없거나 승인받았다
- [ ] 비밀정보와 개인정보가 코드, 테스트, 로그에 없다
- [ ] 설명을 읽고 내가 이해한 코드다. 이해하지 못한 코드는 병합하지 않는다

PR 본문의 **AI 사용** 항목에 에이전트가 작성·수정한 범위를 적는다.

## 10. 처음 쓰는 개발자를 위한 준비

전체 문서 목차는 [Contents.md](Contents.md)를 본다. 설치·스택별 문서는 아래와 같다.

- Cursor 설치 (Windows): [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)
- Cursor 설치 (macOS): [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)
- Cursor 유용한 플러그인: [02-03-CURSOR_PLUGINS.md](02-03-CURSOR_PLUGINS.md)
- React 개발 도구·플러그인 (Windows): [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md)
- React 개발 도구·플러그인 (macOS): [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md)
- React 실행·디버깅 (Cursor): [03-03-REACT_RUN_DEBUG.md](03-03-REACT_RUN_DEBUG.md)
- Spring Boot 개발 도구·플러그인 (Windows): [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md)
- Spring Boot 개발 도구·플러그인 (macOS): [04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md)
- Spring Boot 실행·디버깅 (Cursor): [04-03-SPRINGBOOT_RUN_DEBUG.md](04-03-SPRINGBOOT_RUN_DEBUG.md)
- Spring Boot·React 빌드·배포·실행 (Windows/macOS): [05-01-DEPLOY_SPRINGBOOT_REACT.md](05-01-DEPLOY_SPRINGBOOT_REACT.md)
- Git 프로그램·플러그인: [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md)
- Python 개발 도구·플러그인 (Windows): [07-01-PYTHON_SETUP_WINDOWS.md](07-01-PYTHON_SETUP_WINDOWS.md)
- Python 개발 도구·플러그인 (macOS): [07-02-PYTHON_SETUP_MAC.md](07-02-PYTHON_SETUP_MAC.md)

| 항목 | 확인 |
| --- | --- |
| Rule 인식 | 사이드바 **Customize → Rules**에 `.cursor/rules`의 10개 파일이 보인다 |
| Skill 인식 | **Customize → Skills**에 5개가 보이고, 채팅에서 `/`로 찾을 수 있다 |
| 작업 공간 신뢰 | 저장소 폴더를 신뢰했다. 신뢰하지 않으면 프로젝트 Hook이 실행되지 않는다 |
| Hook 실행 환경 | 터미널에서 `python --version`이 3.10 이상으로 나온다 |
| Hook 동작 | **Customize → Hooks** 또는 출력 패널의 **Hooks** 채널에 오류가 없다 |

macOS는 기본으로 `python` 명령이 없을 수 있다. 없으면 Hook이 실행되지 않으니 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)의 Python 단계를 따른다.

## 11. 자주 묻는 질문

**에이전트가 Rule과 다르게 코드를 만들었다.**
Rule은 지침이라 완벽하게 지켜지지 않을 수 있다. 어떤 Rule의 어느 항목을 어겼는지 짚어서 다시 요청한다. 같은 실수가 반복되면 Rule 문장을 구체적으로 고치는 PR을 올린다.

**에이전트가 자꾸 질문만 한다.**
요청에 범위, 조건, 기존 코드 위치가 빠져 있을 가능성이 크다. 6장의 네 항목을 채워서 요청한다.

**급해서 Hook을 끄고 싶다.**
끄지 않는다. 필요한 명령은 내용을 확인하고 직접 터미널에서 실행한다. Hook 변경은 보안 정책 변경이라 승인이 필요하다.

**에이전트에게 운영 서버 로그를 보여 줘도 되나.**
개인정보와 인증정보를 가린 뒤에만 준다. 외부 전송이 허용된 데이터 등급인지 먼저 확인한다.

## 12. 변경 관리

- Rule, Skill, Hook 변경은 모두 PR로 올리고 변경 사유와 영향 범위를 적는다.
- 반복되는 리뷰 지적은 Rule이나 CI 검사로 옮긴다.
- 쓰지 않는 Skill과 중복된 Rule은 분기마다 정리한다.

| 파일 | 위치 |
| --- | --- |
| 문서 목차 | `docs/Contents.md` |
| 조직 표준 | `docs/01-01-CURSOR_DEVELOPMENT_STANDARD.md` |
| 이 가이드 | `docs/01-02-CURSOR_AGENT_GUIDE.md` |
| Markdown 표준 | `docs/01-03-MARKDOWN_GUIDE.md` |
| 용어집 | `docs/Dictionary.md` |
| Rule | `.cursor/rules/` |
| Skill | `.agents/skills/` |
| Hook 설정 | `.cursor/hooks.json` |
| Hook 스크립트 | `.cursor/hooks/` |
