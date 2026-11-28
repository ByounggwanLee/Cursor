---
name: security-review
description: Reviews authentication, authorization, injection, XSS, secrets, personal data, JWT, CORS and CSRF, and file upload handling against the project security rule, and reports risks with exploit conditions and fixes. Use when the user asks for a security review or when changing auth, JWT, input handling, file upload, or configuration secrets.
---

# 보안 리뷰

> 아키텍트 노트
> 보안 리뷰는 "정상 사용자가 쓸 때 동작하는가"가 아니라 "악의적인 사용자가 무엇을 할 수 있는가"를 묻는다.
> 발견에는 반드시 악용 조건을 적는다. 조건을 설명하지 못하면 위험도를 낮추거나 확인 필요로 둔다.
> 리뷰 중에 실제 secret 값, 운영 설정 값을 출력하지 않는다.

## 입력

- 리뷰 대상: diff, PR, 파일, 설정
- 인증 방식: 세션, JWT, API 키
- 공개 API 여부

## 기준 Rule

`.cursor/rules/40-security.mdc`, `50-database.mdc`, `70-logging-observability.mdc`, `30-react.mdc`

## 절차

```text
보안 리뷰 진행:
- [ ] 1. 진입점과 신뢰 경계 표시
- [ ] 2. 인증과 인가
- [ ] 3. 입력과 인젝션
- [ ] 4. 출력과 노출
- [ ] 5. 비밀정보와 개인정보
- [ ] 6. 토큰, 세션, CORS, CSRF
- [ ] 7. 파일과 외부 연계
- [ ] 8. 결과 작성
```

### 1. 진입점

변경된 API 경로, 업로드 지점, 외부 호출, 배치 입력을 나열하고 각 진입점의 인증 필요 여부를 표시한다.

### 2. 인증과 인가

| 확인 | 흔한 결함 |
| --- | --- |
| 인증 | 새 경로가 `permitAll`에 들어감 |
| 기능 권한 | 관리자 기능에 역할 검사가 없음 |
| 데이터 권한 | 경로 `id`만으로 다른 사용자 데이터 조회·수정 가능 (IDOR) |
| 상태 코드 | 인증 실패와 권한 부족이 같은 응답 |
| 화면 의존 | 버튼 숨김만 있고 API 검사가 없음 |

### 3. 입력과 인젝션

- SQL: `${}`, 문자열 연결, 허용 목록 없는 정렬
- 명령: 사용자 입력이 OS 명령에 들어감
- 경로: 파일 경로에 `../`
- 역직렬화: 신뢰할 수 없는 입력의 Java 직렬화, 다형 JSON 타입
- 검증: Request DTO에 `@Valid`와 크기 제한이 있는가

### 4. 출력과 노출

- `dangerouslySetInnerHTML`, HTML 직접 출력
- 오류 응답의 스택, SQL, 클래스 이름
- 로그인 실패 메시지로 계정 존재 여부 노출
- 검증 오류에 비밀번호 값 반사
- 열린 리다이렉트

### 5. 비밀정보와 개인정보

- 소스, 테스트, 설정 파일의 secret, 계정, 키
- `VITE_` 변수의 secret
- 로그와 `toString`의 비밀번호, 토큰, 개인정보
- 비밀번호 저장 방식(적응형 해시인가)
- 응답 DTO에 불필요한 개인정보

### 6. 토큰, 세션, CORS, CSRF

- JWT 서명, 만료, 발급자, 대상 검사. 알고리즘 고정
- Refresh Token 저장 위치, 재사용 감지
- 토큰을 URL, localStorage, 로그에 두는가
- CORS `*`와 자격 증명 동시 허용
- 쿠키 인증인데 CSRF가 꺼져 있는가

### 7. 파일과 외부 연계

- 업로드 크기, MIME, 확장자 서버 검사
- 저장 파일명과 경로를 서버가 만드는가
- 외부 API timeout, 응답 검증, 인증 헤더 로그 제외

## 위험도

| 위험도 | 기준 | 예 |
| --- | --- | --- |
| 심각 | 인증 없이 데이터 유출·변경, 원격 실행 | SQL 인젝션, 인증 우회, secret 커밋 |
| 높음 | 인증된 사용자가 권한 밖 접근 | IDOR, 역할 검사 누락 |
| 보통 | 조건이 맞으면 정보 노출 | 스택 노출, 개인정보 로그 |
| 낮음 | 방어 계층 약화 | 보안 헤더 누락, 긴 토큰 만료 |

## 결과 형식

```markdown
## 요약
- 대상:
- 결론: 병합 가능 / 수정 후 병합 / 병합 불가

## 발견
### 1. [심각|높음|보통|낮음] [파일:라인] 제목
- 문제:
- 악용 조건:
- 영향:
- 수정안:

## 확인하지 못한 항목
- 운영 설정, 인프라 정책 등 코드 밖 항목

## 남은 위험
```

## 예시

```markdown
### 1. [높음] [OrderController.java:31] 다른 사용자의 주문을 조회할 수 있다
- 문제: `GET /api/v1/orders/{id}`가 주문 소유자를 확인하지 않는다.
- 악용 조건: 로그인한 사용자가 `id`를 바꿔 요청한다.
- 영향: 다른 사용자의 주소, 연락처, 결제 금액이 노출된다.
- 수정안: Service에서 인증 사용자 ID와 `order.userId`를 비교하고 다르면 `ACCESS_DENIED`(403)를 던진다.
```

## 하지 않는 것

- secret 값, 운영 설정 값을 결과에 그대로 옮기지 않는다.
- 공격 코드를 실제 서버에 실행하지 않는다.
- 보안 설정을 직접 완화하거나 변경하지 않는다. 수정안만 제시하고 승인을 받는다.
