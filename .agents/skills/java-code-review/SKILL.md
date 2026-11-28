---
name: java-code-review
description: Reviews Java and Spring Boot changes for correctness, design, transactions, performance, security, and compatibility against the project rules, and reports findings by severity. Use when reviewing Java code, a diff, a pull request, or when the user asks for a Java code review.
---

# Java 코드 리뷰

> 아키텍트 노트
> 리뷰의 목적은 취향을 맞추는 것이 아니라 운영에서 터질 결함을 병합 전에 찾는 것이다.
> 그래서 결함과 제안을 반드시 구분한다. 결함이 아닌 의견으로 PR을 막지 않는다.

## 입력

- 리뷰 대상: diff, PR, 파일 목록 중 하나
- 변경 목적: PR 설명이나 이슈. 없으면 diff에서 추정하고 추정임을 밝힌다.

## 기준 Rule

| 관점 | Rule |
| --- | --- |
| 언어 | `.cursor/rules/10-java21.mdc` |
| 계층, 트랜잭션 | `.cursor/rules/20-springboot.mdc` |
| 보안 | `.cursor/rules/40-security.mdc` |
| DB | `.cursor/rules/50-database.mdc` |
| API 계약 | `.cursor/rules/60-api.mdc` |
| 로그 | `.cursor/rules/70-logging-observability.mdc` |
| 테스트 | `.cursor/rules/80-testing-quality.mdc` |

## 절차

```text
리뷰 진행:
- [ ] 1. 변경 목적을 한 문장으로 정리
- [ ] 2. 변경 파일과 호출부, 관련 테스트 읽기
- [ ] 3. 관점별 확인
- [ ] 4. 각 발견을 심각도로 분류
- [ ] 5. 결과 작성
```

1. **목적 정리**: 무엇을 바꾸려는 변경인지 정한다. 목적과 다른 변경이 섞여 있으면 그 자체를 지적한다.
2. **범위 확장**: diff만 보지 않는다. 바뀐 메서드를 호출하는 곳, 바뀐 DTO를 쓰는 곳, 관련 테스트를 함께 읽는다.
3. **관점별 확인**: 아래 표를 순서대로 본다.
4. **분류**: 각 발견에 심각도를 붙인다.
5. **작성**: 결과 형식을 따른다.

## 관점별 확인

| 관점 | 확인할 것 |
| --- | --- |
| 정확성 | 경계값, null, 빈 컬렉션, 예외 원인 유지, 동등성 비교, 시간대 |
| 설계 | Controller의 업무 로직, Entity 반환, 계층 역방향 호출, 중복 구현 |
| 트랜잭션 | 변경 메서드의 `@Transactional`, 내부 호출로 빠진 트랜잭션, 트랜잭션 안의 외부 호출 |
| 동시성 | Singleton의 가변 필드, 동시 갱신 잠금, Virtual Thread 한도 |
| 성능 | N+1, 페이징 없는 목록, 루프 안 쿼리, 불필요한 조회 |
| 보안 | 입력 검증, 바인딩 없는 SQL, 권한 검사 누락, secret과 개인정보 로그 |
| 호환 | public 시그니처, API 필드, 오류 코드, DB 컬럼 변경 |
| 운영 | 예외 중복 로그, 레벨 오용, timeout 없는 외부 호출 |
| 테스트 | 정상·경계·예외 테스트 여부, 단언 약화, 삭제된 테스트 |

## 심각도

| 심각도 | 기준 | 병합 |
| --- | --- | --- |
| 심각 | 데이터 손상, 보안 취약점, 장애, 계약 파괴 | 고치기 전 병합 불가 |
| 보통 | 특정 조건에서 오동작, 성능 저하, 운영 추적 불가 | 고치거나 후속 이슈 합의 |
| 제안 | 가독성, 이름, 구조 개선 | 작성자 판단 |

추측만으로 심각을 붙이지 않는다. 재현 조건을 설명할 수 없으면 "확인 필요"로 적는다.

## 결과 형식

```markdown
## 리뷰 요약
- 변경 목적:
- 결론: 병합 가능 / 수정 후 병합 / 병합 불가

## 심각
### 1. [파일:라인] 제목
- 문제:
- 재현 조건:
- 영향:
- 수정안:

## 보통
...

## 제안
...

## 확인한 범위
- 읽은 파일, 실행한 테스트

## 남은 위험
- 확인하지 못한 항목
```

## 예시

```markdown
### 1. [UserService.java:42] 외부 결제 호출이 DB 트랜잭션 안에 있다
- 문제: `@Transactional` 메서드 안에서 `paymentClient.approve`를 호출한다.
- 재현 조건: 결제 서버 응답이 read timeout(5초)까지 늦어질 때
- 영향: 그동안 DB 커넥션과 행 잠금이 유지되어, 동시 요청이 많으면 커넥션 풀이 고갈된다.
- 수정안: 주문 저장 트랜잭션을 먼저 커밋하고, 결제 승인은 트랜잭션 밖에서 호출한 뒤 결과를 별도 트랜잭션으로 반영한다.
```

## 하지 않는 것

- 포맷과 취향 문제를 심각으로 올리지 않는다.
- 리뷰 중에 코드를 직접 고치지 않는다. 사용자가 요청하면 그때 고친다.
- 결함이 없을 때 억지로 지적을 만들지 않는다. 확인한 범위와 남은 위험만 적는다.
