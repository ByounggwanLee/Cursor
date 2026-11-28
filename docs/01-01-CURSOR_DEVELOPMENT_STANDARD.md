# 01-01. Cursor 개발 표준

목차: [Contents.md](Contents.md)

## 1. 표준 구성 목표

Cursor를 단순 자동완성 도구가 아니라 개발 표준을 준수하는 AI 개발 환경으로 운영한다. 핵심 목표는 다음과 같다.

1. 일관성: 모든 개발자가 동일한 아키텍처·코딩·API·보안 규칙을 적용한다.
2. 생산성: 반복되는 개발 절차를 Skill로 재사용한다.
3. 통제성: 위험한 파일 접근·명령 실행을 Hook 및 권한 정책으로 통제한다.
4. 검증성: 컴파일·테스트·정적 분석·보안 검사는 CI/CD에서 객관적으로 검증한다.
5. 추적성: AI가 변경한 파일, 수행한 테스트, 남은 위험을 리뷰와 PR에 남긴다.

## 2. 전체 권장 아키텍처

```text
Developer
   |
   v
Cursor IDE / Agent
   |
   +-- Project Rules (.cursor/rules/*.mdc)
   |      +-- Common / Java 21 / Spring Boot / React
   |      +-- Security / Database / API / Logging / Quality / Git
   |
   +-- Agent Skills (.agents/skills/**/SKILL.md)
   |      +-- Java Code Review / API Development
   |      +-- SQL Review / Security Review / Unit Test
   |
   +-- Hooks (.cursor/hooks.json)
   |      +-- 위험 명령 차단 / 파일 편집 후 검사 / 감사
   |
   +-- MCP (승인된 사내 시스템 연계)
          +-- 이슈·문서·형상관리·관측 도구
   |
   v
Git Repository
   |
   v
CI/CD Quality Gate
   +-- Build / Unit & Integration Test
   +-- Lint / Formatter / Static Analysis
   +-- SAST / SCA / Secret Scan / License Scan
   +-- Artifact / Approval / Deployment
```

**통제 원칙:** Rules와 Skills는 AI의 행동 지침이며 강제 보안 경계가 아니다. Hook은 실행 단계의 보조 통제이고, 최종 품질·보안 게이트는 CI/CD와 서버 측 권한 통제에 둔다.

## 3. 디렉터리 구조

```text
repository/
├── .cursor/
│   ├── rules/
│   │   ├── 00-common.mdc
│   │   ├── 10-java21.mdc
│   │   ├── 20-springboot.mdc
│   │   ├── 30-react.mdc
│   │   ├── 40-security.mdc
│   │   ├── 50-database.mdc
│   │   ├── 60-api.mdc
│   │   ├── 70-logging-observability.mdc
│   │   ├── 80-testing-quality.mdc
│   │   └── 90-git-delivery.mdc
│   ├── hooks.json
│   └── hooks/
│       └── shell_guard.py
├── .agents/
│   └── skills/
│       ├── java-code-review/SKILL.md
│       ├── api-development/SKILL.md
│       ├── sql-review/SKILL.md
│       ├── security-review/SKILL.md
│       └── unit-test/SKILL.md
├── docs/
│   ├── Contents.md
│   ├── 01-01-CURSOR_DEVELOPMENT_STANDARD.md
│   ├── 01-02-CURSOR_AGENT_GUIDE.md
│   ├── 01-03-MARKDOWN_GUIDE.md
│   ├── Dictionary.md
│   ├── 02-01-INSTALL_WINDOWS.md
│   ├── 02-02-INSTALL_MAC.md
│   ├── 02-03-CURSOR_PLUGINS.md
│   ├── 03-01 ~ 03-03 React
│   ├── 04-01 ~ 04-03 Spring Boot
│   ├── 05-01-DEPLOY_SPRINGBOOT_REACT.md
│   ├── 06-01-GIT_SETUP.md
│   └── 07-01 ~ 07-02 Python
├── backend/
├── frontend/
└── README.md
```

## 4. Rule 설계 기준

### 4.1 Rule 적용 방식

| Rule | 적용 | 대상 | 목적 |
|---|---|---|---|
| 00-common | Always Apply | 전체 | 공통 원칙·안전·작업 절차 |
| 10-java21 | Glob | `**/*.java` | Java 21 언어·코딩 규칙 |
| 20-springboot | Glob | Java 및 Spring 설정 | Spring 계층·트랜잭션·보안 |
| 30-react | Glob | TS/TSX/JS/JSX/CSS | React·TypeScript 규칙 |
| 40-security | Glob | 코드·설정 | 보안·개인정보 |
| 50-database | Glob | SQL·Mapper·Repository | SQL·트랜잭션·DB |
| 60-api | Glob | Controller·DTO·API 명세 | API 계약 |
| 70-logging | Glob | 코드·로그 설정 | 운영 추적성 |
| 80-testing | Glob | 테스트·빌드 설정 | 테스트·품질 |
| 90-git | Glob | 전체 파일 | Git·배포 안전 |

### 4.2 Rule 작성 원칙
- 하나의 Rule은 하나의 책임을 갖도록 분리한다.
- `description`은 Agent가 언제 적용해야 하는지 이해할 수 있도록 구체적으로 작성한다.
- 파일 패턴이 중복 적용될 수 있으므로 내용 간 충돌을 제거한다.
- Rule은 간결하고 실행 가능한 문장으로 작성한다.
- 공통 표준이 바뀌면 Rule과 실제 린터/테스트 설정을 함께 변경한다.
- 프로젝트 고유 규격은 별도 Rule로 추가하고 공통 Rule을 과도하게 비대하게 만들지 않는다.

## 5. Skill 설계 기준

Rule이 “항상 지켜야 할 기준”이라면 Skill은 “특정 업무를 수행하는 절차”다.

| Skill | 입력 | 주요 수행 | 완료 기준 |
|---|---|---|---|
| java-code-review | 코드/diff | 정확성·설계·성능·보안 리뷰 | 심각도별 Findings |
| api-development | API 요구사항 | 계약·DTO·Service·테스트 구현 | 명세/구현/테스트 정합 |
| sql-review | SQL·DDL·실행계획 | 정확성·보안·성능·잠금 리뷰 | 위험 및 개선안 |
| security-review | 코드·설정 | 인증·인가·주입·비밀정보 검사 | 위험도·수정안 |
| unit-test | 변경 코드 | 정상·경계·오류 테스트 작성 | 테스트 실행 결과 |

Skill은 `.agents/skills/<skill-name>/SKILL.md` 형태로 저장한다. Cursor는 `.agents/skills/` 및 `.cursor/skills/` 등 프로젝트 Skill 경로를 지원한다. 조직 내 다른 Agent 도구와 공유할 가능성이 있으면 Agent Skills 표준을 따르는 `.agents/skills/`를 우선 검토한다.

## 6. Hook 운영 기준

### 6.1 권장 적용 대상
- 위험한 Shell 명령 차단
- 비밀정보 파일 접근 차단 또는 경고
- 편집 후 formatter/linter 실행
- 명령 실행과 파일 변경 감사 로그
- 승인된 MCP 도구만 사용하도록 제어

### 6.2 적용 시 주의사항
- Hook은 개발자 PC와 실행 환경에 따라 동작이 달라질 수 있다.
- Windows에서는 Hook 명령이 PowerShell을 통해 실행될 수 있으므로 Python/PowerShell 등 팀 표준 런타임을 정한다.
- Hook 실패 시 기본 동작(fail-open/fail-closed)을 보안 위험에 맞게 설계한다.
- 차단 규칙은 오탐과 우회 가능성을 테스트한다.
- 본 패키지의 `shell_guard.py`는 예시이며 완전한 Shell 파서나 보안 경계가 아니다.
- 운영 DB·배포·외부 시스템은 Hook만 믿지 말고 계정 권한, 네트워크 정책, 승인 프로세스로 통제한다.

### 6.3 예시
`.cursor/hooks.json`은 선택 적용 예시다. 위험 명령 패턴을 검사하고 차단하는 Python 스크립트를 호출한다. 조직 표준과 Windows 실행 환경을 검증한 후 활성화한다. 불필요하면 `hooks.json`을 제거해도 Rules/Skills는 정상 사용할 수 있다.

## 7. 기술별 개발 표준

### 7.1 Java 21
- Java 21 LTS 및 프로젝트 toolchain 준수
- Preview 기능은 승인 없이 사용하지 않음
- 불변 객체, Record, Optional의 적절한 사용
- 날짜/시간은 `java.time`, 금액은 `BigDecimal`
- 리소스는 try-with-resources
- Virtual Threads는 I/O 특성·라이브러리 호환성 검증 후 적용
- JUnit 5 등 프로젝트 테스트 표준 준수

### 7.2 Spring Boot 3.x
- Controller / Service(Application) / Domain / Repository(Mapper) 책임 분리
- DTO와 Entity 분리, Bean Validation 적용
- 생성자 주입, `@ConfigurationProperties` 기반 설정
- 업무 단위 트랜잭션, JPA N+1 및 MyBatis SQL 검토
- 전역 예외 처리 및 표준 오류 응답
- Spring Security 기반 인증·인가, JWT 검증
- Feign/HTTP Client timeout, retry, circuit breaker
- HikariCP, Actuator, MDC 및 추적성 관리

### 7.3 React + TypeScript
- strict TypeScript, `any` 최소화
- 기능 단위 컴포넌트/훅/API 구조
- 서버 상태와 UI 상태 분리
- 공통 API Client 및 오류 처리
- 접근성·로딩·빈 결과·오류 상태 제공
- 테스트·린트·타입 검사·빌드 수행

## 8. CI/CD 품질 게이트

| 단계 | 필수 검사 예시 | 실패 시 |
|---|---|---|
| Commit/PR | 포맷, lint, secret scan | 병합 차단 |
| Build | Gradle/npm build, compile | 병합 차단 |
| Test | Unit/Integration/E2E | 기준 미달 시 차단 |
| Static Analysis | SonarQube/ESLint/Checkstyle 등 | Quality Gate 실패 시 차단 |
| Security | SAST/SCA/Container scan | 정책 기준 초과 시 차단 |
| License | 오픈소스 라이선스 검사 | 승인 전 반입 금지 |
| Deploy | 승인, 환경 분리, 롤백 계획 | 승인 후 배포 |

도구와 기준값은 조직의 보안·품질 정책을 우선한다. 예시 도구를 반드시 도입해야 한다는 의미는 아니다.

## 9. AI Agent 작업 표준 프롬프트 예시

### 신규 API 개발
- 먼저 기존 API 패턴, 공통 응답, 예외 처리, 인증·인가, DB 접근 방식을 조사한다.
- 기존 표준을 따르는 구현 계획을 제시한다.
- 승인된 범위만 수정하고 DTO, Service, Repository/Mapper, 테스트, OpenAPI 문서를 정합하게 구현한다.
- 빌드와 관련 테스트를 실행하고 결과를 보고한다.

### 코드 리뷰
- 현재 diff만이 아니라 관련 호출부와 테스트를 확인한다.
- 정확성, 보안, 성능, 운영성, 하위 호환성 관점에서 리뷰한다.
- 심각도, 파일/라인, 재현 조건, 영향, 수정안을 제시한다.
- 단순 스타일 의견과 실제 결함을 구분한다.

### 장애 분석
- 로그·trace ID·호출 경로·설정·최근 변경을 근거로 분석한다.
- 원인으로 확인된 사실과 가설을 분리한다.
- 운영 데이터 변경이나 재시작·배포는 실행하지 말고 승인 절차를 요청한다.
- 임시 조치와 근본 조치를 구분한다.

## 10. 보안 및 폐쇄망 환경 고려사항

- 사내 LLM Gateway, 승인된 모델 및 MCP 서버만 사용한다.
- 소스코드/설계서/로그의 외부 전송 가능 여부를 데이터 등급별로 정의한다.
- 사내 Nexus/Artifactory 미러를 사용하고 외부 패키지 직접 다운로드를 제한한다.
- `.env`, 인증서, 키 파일, 운영 설정은 AI 컨텍스트에서 제외하거나 접근 통제한다.
- 프롬프트/Agent 실행 로그의 보존 기간과 접근권한을 정의한다.
- 고객정보·계좌정보·개인정보·인증정보는 테스트 데이터에서도 마스킹한다.
- 개발자 PC, 원격 개발환경, Cloud Agent 각각의 데이터 경로와 통제를 확인한다.

## 11. 운영 거버넌스

| 역할 | 책임 |
|---|---|
| 아키텍트 | 공통 아키텍처·기술 Rule 승인 |
| Backend Lead | Java/Spring 표준과 API·DB 패턴 관리 |
| Frontend Lead | React/TypeScript 표준 관리 |
| Security 담당 | 보안 Rule, Hook, 비밀정보 정책 검토 |
| DevOps/플랫폼 | CI/CD 품질 게이트, MCP/실행환경 통제 |
| 개발자 | AI 생성 코드 검토, 테스트, 변경 책임 |

### 변경관리
- Rule/Skill 변경은 PR로 관리한다.
- 변경 사유, 영향 범위, 적용일, 담당자를 기록한다.
- 분기별로 중복·오래된 규칙과 미사용 Skill을 정리한다.
- 반복 결함을 수집해 Rule 또는 CI 검사로 전환한다.
- 조직 공통 규칙과 프로젝트별 예외를 명확히 구분한다.

## 12. 도입 로드맵

| 단계 | 기간 예시 | 작업 | 산출물 |
|---|---|---|---|
| Pilot | 1~2주 | 단일 프로젝트에 공통/언어 Rule 적용 | 초기 Rule |
| Standardize | 2~4주 | 기술별 Rule, Skill 보완 | 표준 패키지 |
| Control | 2~4주 | Hook, 보안·품질 게이트 적용 | 통제 기준 |
| Scale-out | 이후 | 템플릿화, 여러 프로젝트 확산 | 조직 공통 저장소 |
| Improve | 상시 | 결함·오탐 분석 및 표준 개선 | 버전업 이력 |

## 13. 도입 완료 체크리스트

- [ ] 프로젝트 버전과 실제 기술 스택이 Rule과 일치한다.
- [ ] `.cursor/rules` 파일이 Cursor에서 인식된다.
- [ ] 공통 Rule은 항상 적용되고 기술 Rule은 대상 파일에 적용된다.
- [ ] Skill이 `/` 메뉴 또는 Agent의 관련 작업에서 인식된다.
- [ ] Hook을 켜기 전에 정상/차단/오탐 시나리오를 검증했다.
- [ ] 비밀정보 및 개인정보 보호 정책이 반영되었다.
- [ ] 빌드·테스트·정적 분석·보안 검사가 CI/CD에서 실행된다.
- [ ] AI 생성 변경에 대한 코드 리뷰 책임자가 정해져 있다.
- [ ] 운영 DB·배포·외부 연계 권한이 최소화되어 있다.
- [ ] Rule/Skill 변경 이력과 담당자가 관리된다.

## 14. 공식 참고 문서

- Cursor Rules: https://cursor.com/docs/rules
- Cursor Agent Skills: https://cursor.com/docs/skills
- Cursor Hooks: https://cursor.com/docs/hooks
- Cursor Customize: https://cursor.com/docs/customize-cursor

문서와 기능은 Cursor 버전에 따라 바뀔 수 있으므로 실제 적용 시 공식 문서를 확인한다.
