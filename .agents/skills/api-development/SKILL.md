---
name: api-development
description: Implements or changes a REST API end to end — contract, request and response DTOs, validation, service, repository or mapper, error codes, OpenAPI, and tests — following the project API and Spring Boot rules. Use when adding or changing an API, endpoint, controller, DTO, or OpenAPI spec.
---

# API 개발

> 아키텍트 노트
> API 개발은 Controller를 만드는 일이 아니라 계약을 만드는 일이다.
> 계약(경로, 요청, 응답, 오류 코드)을 먼저 정하고 합의한 뒤에 구현한다. 구현부터 하면 화면과 다른 서비스가 그 구현에 묶인다.

## 입력

- 업무 요구: 누가, 무엇을, 어떤 조건에서
- 기존 API인지 신규 API인지
- 인증 필요 여부와 권한

불명확한 항목이 있으면 구현 전에 질문한다. 특히 권한, 중복 처리, 삭제 방식(물리·논리)은 추측하지 않는다.

## 기준 Rule

`.cursor/rules/60-api.mdc`, `20-springboot.mdc`, `50-database.mdc`, `40-security.mdc`, `80-testing-quality.mdc`

## 절차

```text
API 개발 진행:
- [ ] 1. 기존 패턴 조사
- [ ] 2. 계약 초안 작성과 확인
- [ ] 3. DTO와 검증
- [ ] 4. Service 업무 규칙과 트랜잭션
- [ ] 5. Repository 또는 Mapper
- [ ] 6. Controller
- [ ] 7. 오류 코드
- [ ] 8. OpenAPI
- [ ] 9. 테스트
- [ ] 10. 빌드와 보고
```

### 1. 기존 패턴 조사

다음을 찾아 읽고, 새로 만들지 않고 재사용한다.

- 공통 응답 `ApiResponse`, `PageResponse`
- `BusinessException`, `ErrorCode`, `GlobalExceptionHandler`
- 같은 도메인의 기존 Controller, Service, Repository
- Security 설정의 경로별 권한

### 2. 계약 초안

구현 전에 아래 형태로 정리해 사용자에게 보여 준다. 기존 API를 바꾸는 경우 하위 호환 여부를 함께 적는다.

```text
POST /api/v1/users
인증: 필요 없음
요청: { name: string(1~50, 필수), email: string(이메일, 필수) }
성공: 201, data = { userId, userName, email }
오류:
  400 VALIDATION_FAILED   형식 오류
  409 USER_ALREADY_EXISTS 이메일 중복
하위 호환: 신규 API
```

기존 필드 삭제, 이름 변경, 타입 변경, 필수 필드 추가는 승인 없이 하지 않는다.

### 3. DTO와 검증

- Request와 Response를 분리한다. 이름은 `UserCreateRequest`, `UserUpdateRequest`, `UserResponse`다.
- 형식 검증은 Bean Validation으로 Request에 둔다.
- Response는 화면에 필요한 필드만 둔다. 비밀번호, 내부 상태 값을 넣지 않는다.

### 4. Service

- 업무 규칙(중복, 상태 전이, 권한 소유 확인)은 Service에 둔다.
- 조회는 `readOnly`, 변경은 업무 단위 `@Transactional`이다.
- 외부 API 호출은 DB 트랜잭션 밖에서 한다.
- 실패는 `BusinessException(ErrorCode)`로 던진다.

### 5. Repository 또는 Mapper

- 단순 조회·저장은 JPA, 복잡한 조회는 MyBatis다.
- 목록은 페이징한다. N+1이 없는지 확인한다.
- 스키마 변경이 필요하면 멈추고 변경 SQL과 롤백 SQL을 제시해 승인을 받는다.

### 6. Controller

- `@Valid`를 붙이고 Service에 위임만 한다.
- 생성은 201, 나머지는 200이다. 응답은 `ApiResponse`로 감싼다.

### 7. 오류 코드

- 새 오류는 `ErrorCode`에 추가한다. 같은 의미의 기존 코드가 있으면 재사용한다.
- 이름은 `도메인_상황`, HTTP 상태는 `60-api` 표를 따른다.

### 8. OpenAPI

요약, 설명, 필수 파라미터, 성공 스키마, 오류 상태, 인증 필요 여부를 적는다.

### 9. 테스트

| 대상 | 최소 테스트 |
| --- | --- |
| Service | 정상 1, 업무 예외마다 1, 경계값 |
| Controller | 성공 상태와 응답 필드, 검증 실패 400과 `errors` |
| 직접 작성한 쿼리 | 저장소 테스트 |

### 10. 빌드와 보고

```text
./gradlew test --tests "com.company.project.user.*"
./gradlew build
```

```text
변경 파일:
API 계약: 경로, 요청, 응답, 오류 코드
하위 호환: 신규 / 호환 / 깨짐(승인 여부)
DB 영향: 없음 / 있음(승인 여부)
테스트 결과:
추가 확인:
```

## 하지 않는 것

- Entity를 요청이나 응답으로 쓰지 않는다.
- Controller에서 try-catch로 오류 응답을 만들지 않는다.
- 요청에 없는 API, 필드, 의존성을 추가하지 않는다.
- 테스트를 실행하지 않고 완료라고 보고하지 않는다.
