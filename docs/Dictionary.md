# Dictionary — 개발 용어집

목차: [Contents.md](Contents.md)

이 저장소 문서(`docs/`, Rule, Skill, Hook)를 읽거나 에이전트와 협업할 때 자주 나오는 용어를 정리한다.
정렬은 **영문 A–Z**, **한글 가나다** 두 구역으로 나눈다. 약어는 풀어 쓴 말과 함께 적었다.

관련 문서: [01-01](01-01-CURSOR_DEVELOPMENT_STANDARD.md), [01-02](01-02-CURSOR_AGENT_GUIDE.md), [01-03](01-03-MARKDOWN_GUIDE.md)

---

## 영문 용어 (A–Z)

### A

| 용어 | 설명 |
| --- | --- |
| **Actuator** | Spring Boot에서 헬스·메트릭 등 운영 정보를 HTTP로 노출하는 모듈. 예: `/actuator/health`. |
| **Agent (에이전트)** | Cursor에서 요청을 받아 코드·문서를 조사·수정·실행하는 AI 조수. Rule·Skill·Hook의 제약을 받는다. |
| **API (Application Programming Interface)** | 시스템이 외부(화면·다른 서비스)에 공개하는 호출 계약. 이 저장소에서는 주로 REST API를 말한다. |
| **ApiErrorBody / error** | FE의 `AxError` 대응 타입. `hscode`, `code`, `message`, `details`, `timestamp`, `path`, `fieldErrors`. |
| **ApiResponse** | API 기본 응답 JSON. `success`, `message`, `data`, `error`, `statusCode`, `statusText`, `timestamp`, `path`. Rule `60-api`. |
| **AxError** | 실패 시 `error` 본문 클래스. `hscode`=상태 이름, `code`=`ErrorCode.code`. |
| **AxResponse** | 응답 본문 조립. `statusCode`/`statusText` 포함. 실패는 `failure(...)`. |
| **AxResponseEntity** | Controller 반환 타입. 성공 `ok`/`okPage`/`created`/`updated`/`deleted`, 실패 `error`/`notFound` 등 ErrorCode 팩토리. |
| **CustomException** | `ErrorCode`를 담는 런타임 예외 상위. `BusinessException`·`ValidationException`의 부모. |
| **API Gateway** | 여러 백엔드 API 앞단에서 라우팅·인증·제한을 담당하는 진입점. |
| **API ID** | FE·BE·OpenAPI에서 같은 API를 추적하기 위한 안정적 식별자. 예: `USER-001`. Naming Match 권장. |
| **Attach (디버그 Attach)** | 이미 떠 있는 프로세스(예: `bootRun --debug-jvm`)에 디버거만 연결하는 방식. |
| **AuditorAware** | JPA Auditing에서 `created_by` / `updated_by`에 넣을 현재 사용자 식별자를 제공하는 빈. |

### B

| 용어 | 설명 |
| --- | --- |
| **BaseEntity** | 모든 업무 엔티티가 상속하는 감사 공통 상위. `created_at`/`updated_at`/`created_by`/`updated_by`. Rule `50-database` §3. |
| **Bean** | Spring이 생성·관리하는 객체. DI 컨테이너에 등록된다. |
| **Black** | Python 코드 포맷터. 팀이 쓰면 Cursor에서 Format on Save에 연결한다. |
| **Bookmarks** | 파일 안 특정 줄을 표시해 두고 빠르게 이동하는 확장. |
| **bootJar** | Spring Boot Gradle 태스크. `java -jar`로 실행 가능한 Fat JAR를 만든다. `-plain.jar`와 구분한다. |
| **bootRun** | Spring Boot 앱을 Gradle로 바로 실행하는 태스크. |
| **Branch (브랜치)** | Git에서 독립적으로 커밋을 쌓는 갈래. 예: `main`, `develop`, `feature/...`. |
| **Breakpoint (브레이크포인트)** | 디버거가 실행을 멈추는 코드 위치. |
| **Build** | 소스에서 실행·배포 산출물(JAR, `dist` 등)을 만드는 과정. |

### C

| 용어 | 설명 |
| --- | --- |
| **Call Stack** | 디버그 중 현재까지 호출된 메서드/함수 목록. |
| **CI/CD** | Continuous Integration / Continuous Delivery(또는 Deployment). 빌드·테스트·배포를 자동화하는 파이프라인. |
| **code_policy_guard** | 편집 후 Rule 금지 패턴을 **경고**하는 Hook. `System.out`, `dto.common`, 필드 `@Autowired`, prod/staging DevTools, Controller←Entity/Feign. deny가 아니다. |
| **Commit (커밋)** | Git에 변경을 이력 단위로 저장하는 것. 이 저장소에서는 요청 전 에이전트가 임의 커밋하지 않는다. |
| **CommonMark** | Markdown의 표준화된 명세. 많은 미리보기가 이를 따른다. |
| **Contents.md** | `docs/` 문서의 2 Depth 목차 파일. |
| **Controller** | Spring에서 HTTP 요청을 받아 Service를 호출하고 응답을 반환하는 계층. |
| **CORS (Cross-Origin Resource Sharing)** | 브라우저가 다른 출처(도메인·포트) API를 호출할 때 적용되는 보안 정책. |
| **CRUD** | Create, Read, Update, Delete. 데이터 기본 조작. |
| **Cursor** | 이 저장소가 기준으로 삼는 AI 코딩 IDE. VS Code 계열 UI·확장을 쓴다. |
| **Customize** | Cursor에서 Rule·Skill·Hook을 확인하는 사이드 영역. |

### D

| 용어 | 설명 |
| --- | --- |
| **Debugger / Debug** | 브레이크포인트·한 줄 실행으로 런타임 상태를 조사하는 것. |
| **Deploy (배포)** | 빌드 산출물을 대상 환경에 올리고 실행 가능하게 만드는 것. 운영 배포는 승인이 필요하다. |
| **DevTools (Spring)** | 개발 중 재시작·리로드용. `local` 전용. `prod`/`staging` 포함·활성화 금지. |
| **DI (Dependency Injection)** | 객체가 의존하는 대상을 직접 생성하지 않고 외부(스프링)가 주입하는 방식. |
| **Dictionary.md** | 본 용어집. |
| **diff** | 변경 전후 차이를 보여주는 Git/리뷰 단위. |
| **dist** | Vite/React 빌드 결과 정적 파일이 모이는 디렉터리. |
| **DTO (Data Transfer Object)** | 계층·외부 API 간에 데이터를 나르는 객체. Entity를 API에 그대로 노출하지 않기 위해 쓴다. |

### E

| 용어 | 설명 |
| --- | --- |
| **EditorConfig** | `.editorconfig`로 들여쓰기·문자셋·개행을 에디터 간에 맞추는 설정/확장. |
| **Entity** | DB 테이블과 매핑되는 도메인/영속 객체(JPA 등). |
| **ErrorCode** | 업무 오류 enum. `HttpStatus`·`code`(U/C/A/E/S***)·`message`. Rule `60-api` §4.1. |
| **Error Lens** | 진단(오류·경고)을 코드 줄 옆에 인라인으로 보여주는 Cursor 확장. |
| **ESLint** | JavaScript/TypeScript 코드 품질·스타일 검사 도구. |
| **Extension / Plugin (확장·플러그인)** | Cursor(또는 브라우저)에 기능을 더하는 부가 모듈. |
| **extensions.json** | `.vscode/extensions.json`. 워크스페이스 추천 확장 목록. |

### F

| 용어 | 설명 |
| --- | --- |
| **Fast-forward** | 원격 커밋이 로컬 이력 앞에만 있을 때 분기 없이 이력을 당기는 방식. `git pull --ff-only`가 아니면 동기화를 멈춘다. |
| **Fat JAR / Executable JAR** | 의존성을 포함해 `java -jar`로 실행 가능한 Spring Boot JAR. |
| **fieldErrors** | 검증 실패 시 필드별 오류 목록. `field`, `rejectedValue`, `message`. |
| **feature 브랜치** | 기능 개발용 브랜치. 예: `feature/123-user-signup`. |
| **Feign** | Spring Cloud에서 HTTP 클라이언트를 인터페이스로 선언하는 방식. 외부 API 연동에 쓴다. |
| **fetch** | 브라우저·프론트에서 HTTP 요청을 보내는 Web API. |

### G

| 용어 | 설명 |
| --- | --- |
| **GFM (GitHub Flavored Markdown)** | GitHub에서 확장한 Markdown(표, 체크리스트 등). |
| **Git** | 분산 버전 관리 시스템. |
| **GitHub CLI (`gh`)** | GitHub PR·이슈 등을 터미널에서 다루는 공식 CLI. |
| **GitLens / Git Graph** | Cursor에서 Git 이력·그래프를 보는 확장. |
| **Glob** | 파일 경로 패턴. Rule이 특정 확장자에만 적용될 때 쓴다. 예: `**/*.java`. |
| **Gradle** | Java/Spring 빌드 도구. 이 저장소는 Wrapper(`gradlew`)를 우선한다. |
| **Gradle Wrapper** | 팀·CI가 같은 Gradle 버전을 쓰게 `gradlew`/`gradlew.bat`로 감싼 것. |

### H

| 용어 | 설명 |
| --- | --- |
| **HMR (Hot Module Replacement)** | Vite 개발 서버에서 저장 시 페이지 전체를 새로고침하지 않고 모듈만 교체하는 기능. |
| **hscode** | `AxError`의 HTTP 상태 **이름**(`status.name()`). 예: `NOT_FOUND`. 숫자 `"404"`를 쓰지 않는다. |
| **Hook (훅)** | (1) Cursor: 에이전트 명령·파일 접근 전후를 가로채 허용/차단하는 스크립트(`.cursor/hooks`). (2) React: `useState` 같은 함수형 상태·부수효과 API. 문맥으로 구분한다. |
| **Homebrew (`brew`)** | macOS 패키지 관리자. |
| **hotfix 브랜치** | 운영 긴급 수정용 브랜치. `main`에서 분기한다. |
| **HTTP / HTTPS** | 웹 API·화면 통신 프로토파일. HTTPS는 암호화된 HTTP. |

### I

| 용어 | 설명 |
| --- | --- |
| **IIS** | Windows 웹 서버. 정적 React 배포 옵션 중 하나. |
| **import (Gradle/Maven)** | IDE가 빌드 설정을 읽어 프로젝트를 인식하는 과정. |
| **index.html** | SPA 진입 HTML. React 빌드 산출물의 루트. |

### J

| 용어 | 설명 |
| --- | --- |
| **JaCoCo** | Java 테스트 커버리지 도구. 라인 커버리지 목표 80%. Rule `80-testing-quality`. |
| **JAR** | Java 아카이브. Boot는 실행 가능 JAR를 배포 단위로 쓴다. |
| **Java 21** | 이 저장소 백엔드 기준 LTS JDK 버전. |
| **JDK** | Java Development Kit. 컴파일·실행에 필요. |
| **JPA (Jakarta Persistence API)** | 객체-관계 매핑 표준. Spring Data JPA로 많이 쓴다. |
| **JSON** | API 요청/응답에 흔한 데이터 형식. |
| **JUnit** | Java 단위 테스트 프레임워크. |
| **JVM** | Java Virtual Machine. JAR를 실행하는 런타임. |

### L

| 용어 | 설명 |
| --- | --- |
| **launch.json** | Cursor/VS Code에서 Run·Debug 구성을 담는 파일. |
| **lint / Linter** | 코드 스타일·잠재 결함을 정적 검사하는 것(ESLint, Ruff 등). |
| **Live Reload** | 변경 감지 후 브라우저·앱을 새로고침하는 개발 편의 기능. |
| **lock 파일** | 의존성 버전을 고정하는 파일. 예: `package-lock.json`, `pnpm-lock.yaml`. |
| **Lombok** | Java 보일러플레이트를 줄이는 애노테이션 라이브러리. 예: `@Slf4j`. |
| **LTS** | Long Term Support. 장기 지원 버전(Node LTS, Java 21 등). |

### M

| 용어 | 설명 |
| --- | --- |
| **main / master** | 기본 보호 브랜치. 직접 push 대신 PR로 병합하는 것이 표준. |
| **Mapper (MyBatis)** | SQL과 Java 메서드를 연결하는 MyBatis 구성 요소. |
| **MapStruct** | DTO↔Entity 변환 기본 수단. `mapper/{domain}`에 둔다. Rule `20-springboot`. |
| **Markdown** | 이 저장소 문서·표준 작성에 쓰는 경량 마크업. |
| **mdc** | Cursor Rule 파일 확장자(`.mdc`). Markdown + frontmatter. |
| **Mermaid** | Markdown 코드 블록 안에서 다이어그램을 그리는 DSL. |
| **Mockito** | Java 테스트에서 의존 객체를 가짜로 만드는 라이브러리. |
| **MyBatis** | SQL을 XML/애노테이션으로 명시하는 영속 프레임워크. |

### N

| 용어 | 설명 |
| --- | --- |
| **N+1** | 목록 조회 후 각 행마다 추가 쿼리가 나가 DB 부하가 커지는 문제. |
| **Naming Match** | React API URL·함수·DTO와 Spring Boot Controller·Method·DTO·JSON 필드를 같은 이름으로 맞추는 규칙. Rule `65-fe-be-naming-match`. |
| **nginx** | 리버스 프록시·정적 파일 서버. macOS/Linux 배포에서 자주 씀. |
| **Node.js / npm** | JavaScript 런타임과 기본 패키지 매니저. React/Vite에 필요. |
| **NVM / nvm-windows** | Node 버전을 여러 개 쓰는 도구(선택). |

### O

| 용어 | 설명 |
| --- | --- |
| **OpenAPI** | REST API를 기술하는 명세 형식. 문서·클라이언트 생성에 쓴다. |
| **Open VSX** | Cursor 확장이 가져오는 레지스트리. VS Marketplace와 목록이 다를 수 있다. |
| **Optional** | Java에서 값이 없을 수 있음을 나타내는 타입. 남용하지 않는 것이 표준. |

### P

| 용어 | 설명 |
| --- | --- |
| **package.json** | Node 프로젝트 메타·스크립트·의존성 정의. |
| **PageResponse** | 목록 `data` 페이징 스키마. `content`, `pageable`, `totalElements`, `totalPages`, `first`, `last`, `hasNext`, `hasPrevious`. Rule `60-api` §5. |
| **PATH** | OS가 실행 파일을 찾는 디렉터리 목록. |
| **pip** | Python 패키지 설치 도구. `python -m pip` 권장. |
| **Pylance** | Cursor/VS Code의 Python 언어 서비스 확장. |
| **PR (Pull Request)** | 브랜치 변경을 리뷰·병합하기 위한 요청. |
| **Prettier** | JS/TS/CSS 등 코드 포맷터. |
| **Privacy Mode** | Cursor에서 코드가 학습 등에 쓰이지 않도록 하는 개인정보/보안 관련 설정. |
| **Profile (Spring)** | `local`, `test`, `prod`처럼 설정 묶음을 나누는 단위. `spring.profiles.active`. |
| **Prompt.md** | 사용자 요청과 결과물을 날짜별 표로 남기는 이력 파일. |
| **Props** | React 컴포넌트에 부모에서 전달하는 입력 값. |
| **Proxy (Vite proxy)** | 개발 중 `/api` 요청을 백엔드(예: `8080`)로 넘기는 설정. |
| **Pull** | 원격 커밋을 로컬로 가져오는 것. 이 저장소의 로드 동기화는 `git pull --ff-only`만 쓴다. |
| **Push** | 로컬 커밋을 원격 저장소로 올리는 것. 종료 동기화는 현재 추적 브랜치에 `git push`만 한다. `main`을 명령에 넣은 push는 Hook이 막을 수 있다. |
| **pytest** | Python 대표 테스트 프레임워크. |
| **Python** | Hook 스크립트·Python 앱에 쓰는 언어. Hook은 3.10+, 개발 권장 3.12+. |

### R

| 용어 | 설명 |
| --- | --- |
| **React** | UI를 컴포넌트로 구성하는 프론트엔드 라이브러리. 이 저장소는 함수 컴포넌트+Hooks. |
| **Record (Java)** | 불변 데이터 운반용 Java 문법. DTO에 자주 쓴다. |
| **Remote** | Git 원격 저장소. 예: `origin`. |
| **Repository** | (1) Git 저장소. (2) Spring Data에서 DB 접근 인터페이스. |
| **REST** | HTTP 자원·메서드로 API를 설계하는 스타일. |
| **Rollback (롤백)** | 배포·DB 변경을 이전 상태로 되돌리는 것. |
| **Ruff** | Python lint·포맷 도구(선택). |
| **Rule** | `.cursor/rules/*.mdc`에 두는 AI/개발 행동 지침. Always Apply 또는 Glob. |

### S

| 용어 | 설명 |
| --- | --- |
| **SAST** | Static Application Security Testing. 소스 정적 보안 분석. |
| **SCA** | Software Composition Analysis. 오픈소스 의존성 취약점·라이선스 검사. |
| **secret / 시크릿** | 비밀번호, API 키, 토큰 등. Git·Prompt·로그에 남기지 않는다. |
| **secret_guard** | 시크릿 파일 접근을 통제하는 Hook 스크립트. `application-prod`/`staging` 포함. |
| **session_policy** | `sessionStart`에서 코딩 우선순위(보안·AxResponseEntity·로깅 등)를 주입하는 Hook. |
| **serve** | Node로 정적 파일을 간단히 서빙하는 CLI. SPA는 `-s` 폴백. |
| **Service** | Spring에서 업무 규칙·트랜잭션을 두는 계층. |
| **shell_guard** | 위험 셸 명령을 deny/ask 하는 Hook 스크립트. |
| **Skill** | `.agents/skills/**/SKILL.md`에 정의된 반복 작업 절차. 채팅 `/`로 호출. |
| **SLF4J** | Java 로깅 퍼사드. 구현체는 Logback 등. |
| **Source Map** | 번들/트랜스파일된 코드를 원본 TSX에 매핑해 디버그하게 하는 파일. |
| **SPA (Single Page Application)** | 페이지 전체를 서버가 매번 내리지 않고 클라이언트 라우팅하는 웹 앱. |
| **Spring Boot** | 이 저장소 백엔드 기준 프레임워크(3.x, Java 21). |
| **Spring Boot Dashboard** | Cursor에서 Boot 앱 기동·중지를 다루는 확장 UI. |
| **SQL** | 관계형 DB 질의 언어. |
| **Step Over / Into / Out** | 디버그에서 한 줄 실행, 함수 진입, 함수 탈출. |
| **strict (TypeScript)** | 엄격한 타입 검사 옵션. React 표준에서 사용. |

### T

| 용어 | 설명 |
| --- | --- |
| **Tag (배포 태그)** | 배포 버전을 가리키는 Git 태그. 예: `v1.4.0`. |
| **TODO / FIXME** | 코드에 남기는 후속 작업 표시. Todo Tree 등으로 모을 수 있다. |
| **Todo Tree** | `TODO`/`FIXME` 주석을 트리로 모아 보는 확장. |
| **toolchain (Gradle)** | 빌드가 사용할 JDK 버전을 Gradle이 맞추는 설정. |
| **Transaction (트랜잭션)** | DB 작업을 모두 성공 또는 모두 실패로 묶는 단위. Service에 둔다. |
| **Trust (작업 공간 신뢰)** | Cursor가 프로젝트 Hook 등을 실행하도록 폴더를 신뢰하는 것. |
| **TypeScript** | 타입이 있는 JavaScript. React 표준 스택. |

### U

| 용어 | 설명 |
| --- | --- |
| **URI / URL** | 자원 식별자 / 위치. API 경로에 사용. |
| **uv** | 빠른 Python 패키지·venv 도구(선택, 승인 후). |

### V

| 용어 | 설명 |
| --- | --- |
| **VARIABLES / WATCH** | 디버그 패널에서 변수·표현식 값을 보는 영역. |
| **venv** | Python 프로젝트별 가상환경. 전역 패키지 오염을 막는다. |
| **Vite** | React 개발·빌드에 쓰는 프론트엔드 번들러/개발 서버. |
| **Vitest** | Vite 생태계 단위 테스트 도구. |
| **VM args** | JVM 기동 옵션. 예: `-Dspring.profiles.active=local`. |

### W

| 용어 | 설명 |
| --- | --- |
| **webRoot** | 브라우저 디버그 시 소스 파일이 있는 워크스페이스 경로. |
| **winget** | Windows 패키지 설치 CLI. |
| **Wrapper** | → Gradle Wrapper. |

### X–Z

| 용어 | 설명 |
| --- | --- |
| **XML Mapper** | MyBatis SQL을 정의하는 XML. |
| **YAML / yml** | Spring `application.yml` 등에 쓰는 설정 형식. |

---

## 한글 용어 (가나다)

### ㄱ

| 용어 | 설명 |
| --- | --- |
| **가나다 정렬** | 한글 초성·사전 순 정렬. 본 용어집 한글 구역의 기준. |
| **계층 (레이어)** | Controller–Service–Repository처럼 책임을 나눈 구조. |
| **건강 검사 (Health)** | 앱이 정상인지 확인하는 엔드포인트·절차. |
| **결제/승인 (배포 승인)** | 운영 배포·스키마·보안 변경 전 사람이 허가하는 절차. `00-common` 금지 항목과 연결. |
| **고아 커밋** | (일반 Git) 브랜치에서 벗어난 커밋. 이 문서 세트에서는 거의 쓰지 않음. |
| **공백·줄바꿈 (Markdown)** | 단락은 빈 줄로 구분. 표준 문서는 강제 줄바꿈 트릭보다 짧은 단락을 권장. |
| **관례 (컨벤션)** | 이름·디렉터리·커밋 메시지 등 팀이 합의한 습관. |
| **추천 확장** | `extensions.json`에 적어 Clone 후 설치를 안내하는 팀 공통 확장. |
| **구성 (Configuration)** | Spring·Vite·환경 변수 등 동작 방식을 정하는 설정. |
| **권한** | 인증된 사용자가 무엇을 할 수 있는지. API·Hook·OS 설치 권한 모두 해당. |
| **규칙 (Rule)** | → Rule. |

### ㄴ

| 용어 | 설명 |
| --- | --- |
| **네이밍 매치** | → Naming Match. |
| **네이티브 (Apple Silicon)** | `arm64`에서 돌아가는 실행 파일. Rosetta(`x86_64`)와 구분. |
| **네트워크 프록시** | 회사망에서 외부(PyPI, npm, Gradle)로 나갈 때 IT가 지정하는 중계. |

### ㄷ

| 용어 | 설명 |
| --- | --- |
| **단위 테스트** | 작은 단위(함수·클래스)를 고립해 검증하는 테스트. |
| **대안 텍스트 (alt)** | 이미지 설명이 안 보일 때 쓰는 텍스트. |
| **대상 환경** | local / staging / production 등 배포가 향하는 곳. |
| **동시성** | 여러 요청·스레드가 겹칠 때의 동작. Java Preview 동시성 문법은 승인 없이 쓰지 않음. |
| **동기화 (Git)** | 원격 연결이 있을 때 프로젝트 로드에 `pull`, 종료에 `push`로 이력을 맞추는 절차. `00-common` §4.3, `90-git-delivery` §8. |
| **디버깅** | → Debug. |
| **의존성** | 프로젝트가 쓰는 외부 라이브러리. 추가는 승인 대상. |
| **디렉터리 구조** | `backend/`, `frontend/`, `.cursor/` 등 폴더 배치. |

### ㄹ

| 용어 | 설명 |
| --- | --- |
| **라이선스** | 오픈소스 사용·배포 조건. 신규 라이브러리 도입 시 확인. |
| **로그** | 실행 기록. 시크릿·개인정보를 남기지 않는다. |
| **롤백** | → Rollback. |
| **리액트** | → React. |
| **리버스 프록시** | 클라이언트 요청을 뒤에 있는 앱 서버로 전달하는 서버(nginx, IIS 등). |
| **리뷰** | PR에서 사람이 코드를 검토하는 것. AI 작성 코드도 리뷰 대상. |

### ㅁ

| 용어 | 설명 |
| --- | --- |
| **마이그레이션** | DB 스키마를 버전 단위로 변경하는 작업. 롤백 SQL을 함께 검토. |
| **마크다운** | → Markdown. |
| **매직 넘버** | 의미 없이 코드에 박힌 숫자. 상수·설정으로 외부화. |
| **머지 (병합)** | 브랜치 변경을 대상 브랜치에 합치는 것. |
| **목차** | → Contents.md. |
| **문서 번호** | `대분류-소분류` 형식. 예: `03-01`. |

### ㅂ

| 용어 | 설명 |
| --- | --- |
| **배포** | → Deploy. |
| **배포 묶음 (release)** | JAR·`web/`·설정·스크립트를 버전 폴더/zip으로 묶은 것. |
| **별칭 (앱 실행 별칭)** | Windows Store가 `python`/`node`를 가로채는 설정. 끄지 않으면 개발이 막힐 수 있다. |
| **보안 경계** | Rule만으로 막히지 않는 영역. Hook·CI·서버 권한이 최종 통제. |
| **브랜치** | → Branch. |
| **브레이크포인트** | → Breakpoint. |
| **빌드** | → Build. |

### ㅅ

| 용어 | 설명 |
| --- | --- |
| **사전 (Dictionary)** | 본 문서. 용어의 뜻을 통일해 오해를 줄인다. |
| **상대 경로 링크** | 같은 저장소 문서로 가는 Markdown 링크. 클릭으로 이동. |
| **상태 (React state)** | 컴포넌트가 기억하고 화면을 갱신하는 데이터. |
| **생성 산출물 / 산출물** | 빌드 결과물(JAR, `dist`). Git에 올리지 않는 것이 원칙. |
| **설정 외부화** | URL·비밀번호·포트를 코드가 아니라 설정·환경 변수에 두는 것. |
| **소스 맵** | → Source Map. |
| **스키마** | DB 구조(테이블·컬럼·제약). 변경은 승인 대상. |
| **스니펫** | 에디터에서 짧은 약어로 코드를 삽입하는 조각. |
| **실행명령어 / 실행내용** | Git 명령을 돌릴 때 보여주는 두 항목. 명령 원문과 그 결과를 한글로 적는다. `00-common` §4.4. |
| **시크릿** | → secret. |

### ㅇ

| 용어 | 설명 |
| --- | --- |
| **아키텍트 노트** | Rule/문서에 적힌 “왜 이렇게 정했는지” 설명. |
| **액추에이터** | → Actuator. |
| **앱 실행 별칭** | → 별칭. |
| **에이전트** | → Agent. |
| **엔티티** | → Entity. |
| **여백 (디버그 gutter)** | 코드 줄 왼쪽, 브레이크포인트를 찍는 영역. |
| **영속 / 영속성 컨텍스트** | JPA가 Entity 상태를 추적하는 맥락. |
| **예외** | 정상 흐름이 아닐 때 던지는 오류 객체. API에서는 공통 예외 처리로 변환. |
| **오염 (전역 패키지)** | venv 없이 전역에 패키지를 쌓아 환경이 꼬이는 것. |
| **운영 (production)** | 실제 사용자 트래픽이 있는 환경. 배포·데이터 변경에 승인 필요. |
| **워크스페이스** | Cursor가 연 프로젝트 폴더 범위. |
| **인터프리터 (Python)** | `.py`를 실행하는 Python 실행 파일. 프로젝트는 `.venv`를 고른다. |
| **인라인 코드** | Markdown에서 `` `명령` ``처럼 본문 안에 넣는 코드 표기. |

### ㅈ

| 용어 | 설명 |
| --- | --- |
| **자동화 (CI)** | 푸시/PR 시 검사·빌드를 기계가 수행. |
| **재시작 (Restart)** | 디버그/앱을 다시 기동. |
| **정적 파일** | HTML/JS/CSS처럼 서버가 가공 없이 주는 파일. React `dist`. |
| **정적 분석** | 실행 없이 코드만 보고 문제를 찾는 검사. |
| **정책 (Privacy 등)** | 회사·Cursor 사용 범위. 설치 전 확인. |
| **제로 다운타임** | 배포 중 서비스를 끊지 않는 목표. 이 매뉴얼의 로컬 배포 범위 밖일 수 있음. |
| **좌표 (포트)** | 예: 프론트 `5173`, 백엔드 `8080`, 디버그 `5005`. |
| **중단 (Stop)** | 실행/디버그 세션 종료. |
| **증후군 (N+1)** | → N+1. |

### ㅊ

| 용어 | 설명 |
| --- | --- |
| **차단 (deny)** | Hook이 명령을 실행하지 못하게 막는 것. |
| **참조 (Refs)** | 커밋 메시지에 이슈 번호를 남기는 관례. |
| **초기화 (SDKMAN/nvm)** | 버전 관리 도구가 셸에 PATH를 심는 과정. |
| **체크리스트** | Markdown `- [ ]` 완료 확인 목록. |
| **충돌 (merge conflict)** | 같은 줄을 서로 다르게 고쳐 병합이 막힌 상태. |

### ㅋ

| 용어 | 설명 |
| --- | --- |
| **커밋** | → Commit. |
| **컨테이너 (Docker)** | 앱·DB를 격리된 환경으로 실행하는 단위(선택). |
| **컨벤션** | → 관례. |
| **코드 펜스** | Markdown에서 \`\`\`로 감싼 여러 줄 코드 블록. |
| **커서** | → Cursor. 대화에서 에이전트를 부르는 이름이기도 함. |
| **클라이언트** | API를 호출하는 쪽(브라우저, 다른 서비스). |
| **클린 빌드** | `clean` 후 다시 빌드해 이전 산출물 영향을 제거. |

### ㅌ

| 용어 | 설명 |
| --- | --- |
| **타깃 (빌드 대상)** | 컴파일·패키징 대상 모듈. |
| **태스크 (Gradle/npm/VS Code)** | 빌드·실행 단위 또는 Cursor Tasks. |
| **테스트 프로파일** | 테스트 전용 Spring profile·설정. |
| **토큰** | 인증에 쓰는 문자열. 로그·문서 예시로 실값을 쓰지 않음. |
| **통합 테스트** | 여러 계층·DB를 묶어 검증하는 테스트. |
| **트랜잭션** | → Transaction. |
| **트리셰이킹** | 번들러가 안 쓰는 코드를 제거하는 최적화(Vite/빌드). |

### ㅍ

| 용어 | 설명 |
| --- | --- |
| **파이썬** | → Python. |
| **패키지** | (1) Java `com.daniel...` 네임스페이스. (2) npm/pip 라이브러리. |
| **퍼사드** | 복잡한 하위 시스템을 단순한 인터페이스로 감싼 것. 로깅의 SLF4J 등. |
| **펜스** | → 코드 펜스. |
| **폴백 (SPA)** | 없는 경로를 `index.html`로 돌려 클라이언트 라우팅하게 하는 설정. |
| **포트** | → 좌표. |
| **포맷터** | 코드 모양을 통일하는 도구(Prettier, Black). |
| **표준 (개발 표준)** | 팀이 따르는 구조·이름·절차. `01-01` 및 Rule. |
| **프로파일** | → Profile. |
| **프롬프트** | 사용자·에이전트에게 주는 지시문. `Prompt.md`에 이력을 남긴다. |
| **프론트엔드** | 사용자 화면 쪽(React). |
| **플러그인** | → Extension. |
| **플레인 JAR** | 의존성 없는 `-plain.jar`. `java -jar` 기동용이 아님. |

### ㅎ

| 용어 | 설명 |
| --- | --- |
| **하위 호환** | 기존 클라이언트·API가 깨지지 않게 유지하는 것. API 변경은 승인 대상. |
| **할당 (포트 점유)** | 다른 프로세스가 이미 포트를 쓰는 상태. |
| **해석 (소스 맵)** | 브라우저/디버거가 번들을 원본 위치로 보여주는 것. |
| **헝가리안 표기** | 이 저장소 이름 규칙에서 지양. 의미 있는 이름을 쓴다. |
| **헬스 체크** | → 건강 검사. |
| **확인 (ask)** | Hook이 사용자에게 실행 여부를 묻는 단계. |
| **환경 변수** | OS/프로세스에 주입하는 설정 값. 시크릿 보관에 유리. |
| **훅** | → Hook. |
| **히스토리** | Git 커밋 이력. |

---

## 약어 빠른 찾기

| 약어 | 풀이 |
| --- | --- |
| API | Application Programming Interface |
| CI/CD | Continuous Integration / Continuous Delivery(Deployment) |
| CORS | Cross-Origin Resource Sharing |
| CRUD | Create, Read, Update, Delete |
| DI | Dependency Injection |
| DTO | Data Transfer Object |
| GFM | GitHub Flavored Markdown |
| HMR | Hot Module Replacement |
| JDK | Java Development Kit |
| JPA | Jakarta Persistence API |
| JVM | Java Virtual Machine |
| LTS | Long Term Support |
| PR | Pull Request |
| REST | Representational State Transfer |
| SAST | Static Application Security Testing |
| SCA | Software Composition Analysis |
| SLF4J | Simple Logging Facade for Java |
| SPA | Single Page Application |
| SQL | Structured Query Language |
| URI/URL | Uniform Resource Identifier / Locator |
| YAML | YAML Ain't Markup Language |

---

## 유지 방법

- **의무**: `.md` / `.mdc` 본문을 생성·수정하면 AI는 Rule `00-common` §4.2에 따라 이 파일을 갱신한다. 없으면 생성한다.
- 새 가이드에 **개발자가 알아야 하는 용어**가 생기면 영문·한글 구역에 한 줄 정의를 추가한다.
- 영문은 A–Z, 한글은 가나다 구역의 올바른 초성 아래에 넣고, 표 안에서는 사전순·가나다순으로 둔다.
- 뜻이 Rule과 충돌하면 Rule·`01-01`을 우선하고 용어집을 고친다.
- Contents: [01 표준·에이전트](Contents.md)에 이 문서 링크를 유지한다.
- `Dictionary.md`·`Prompt.md`만 수정했고 새 용어가 없으면 이 파일은 손대지 않아도 된다.
