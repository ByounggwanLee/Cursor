---
name: unit-test
description: Designs, writes, and runs unit tests for changed behavior — success, boundary, and error cases — using JUnit 5 and Mockito for the backend and Vitest with React Testing Library for the frontend, then reports actual results. Use when the user asks for tests or when implementing logic that needs a unit test.
---

# 단위 테스트

> 아키텍트 노트
> 테스트는 "지금 맞다"가 아니라 "나중에 누가 고쳐도 틀리면 알려 준다"를 위한 장치다.
> 그래서 구현 방식이 아니라 업무 규칙을 검증한다. 내부 메서드 호출 순서를 단언하는 테스트는 리팩터링을 막기만 한다.

## 입력

- 테스트할 클래스, 함수, 컴포넌트
- 변경된 업무 규칙. 없으면 코드에서 규칙을 뽑아 먼저 목록으로 보여 준다.

## 기준 Rule

`.cursor/rules/80-testing-quality.mdc`

## 절차

```text
테스트 진행:
- [ ] 1. 대상의 업무 규칙 목록 만들기
- [ ] 2. 규칙별 정상, 경계, 예외 케이스 정하기
- [ ] 3. 기존 테스트와 Fixture 확인
- [ ] 4. 테스트 작성
- [ ] 5. 실행
- [ ] 6. 실패 분석
- [ ] 7. 보고
```

### 1. 업무 규칙 목록

```text
UserService.createUser
- 이메일이 이미 있으면 USER_ALREADY_EXISTS
- 이름은 1~50자
- 저장 후 UserResponse를 반환한다
```

### 2. 케이스 설계

| 규칙 | 정상 | 경계 | 예외 |
| --- | --- | --- | --- |
| 이메일 중복 | 새 이메일이면 저장 | - | 있으면 `USER_ALREADY_EXISTS`, 저장 안 함 |
| 이름 길이 | 10자 통과 | 50자 통과, 51자 실패 | 빈 값 실패 |

규칙이 없는 getter, setter, 단순 위임에는 테스트를 만들지 않는다.

### 3. 기존 자산 확인

같은 대상의 기존 테스트, Fixture, 테스트 설정을 찾아 재사용한다. 테스트 위치는 대상과 같은 패키지다.

### 4. 작성

**백엔드 (JUnit 5, Mockito)**

- 협력 객체는 `@Mock`, 대상은 `@InjectMocks`다. Spring 컨텍스트를 띄우지 않는다.
- 메서드 이름은 기대 결과를 한글 문장으로 쓴다.
- given, when, then으로 나눈다.
- 예외는 타입과 `ErrorCode`를 함께 단언한다.
- 부수 효과가 업무 규칙이면 검증한다. 예: 실패 시 `save`가 호출되지 않음.

```java
@Test
void 이미_등록된_이메일이면_가입할_수_없다() {
    // given
    var request = new UserCreateRequest("홍길동", "hong@example.com");
    given(userRepository.existsByEmail(request.email())).willReturn(true);

    // when, then
    assertThatThrownBy(() -> userService.createUser(request))
            .isInstanceOf(BusinessException.class)
            .extracting("errorCode")
            .isEqualTo(ErrorCode.USER_ALREADY_EXISTS);
    then(userRepository).should(never()).save(any());
}
```

**프론트 (Vitest, React Testing Library)**

- 화면에 보이는 문구, 역할, 레이블로 요소를 찾는다.
- API 함수는 `vi.mock`으로 바꾼다.
- loading, success, empty, error 중 바뀐 상태를 검증한다.

```tsx
it('저장 중에는 저장 버튼을 다시 누를 수 없다', async () => {
  vi.mocked(createUser).mockReturnValue(new Promise(() => {}))
  render(<UserForm />)
  await user.click(screen.getByRole('button', { name: '저장' }))
  expect(screen.getByRole('button', { name: '저장' })).toBeDisabled()
})
```

### 5. 실행

```text
백엔드: ./gradlew test --tests "com.company.project.user.UserServiceTest"
프론트: npm test -- UserForm
```

### 6. 실패 분석

- 실패하면 먼저 운영 코드가 틀렸는지 확인한다.
- 운영 코드 결함이면 테스트를 고치지 않고 결함으로 보고한다.
- 테스트가 틀렸으면 이유를 적고 고친다.
- 단언을 지우거나 약하게 바꿔 통과시키지 않는다.

### 7. 보고

```text
대상:
추가한 테스트: 케이스 이름 목록
실행 명령:
결과: 통과 n / 실패 n / 실행 못함(이유)
발견한 결함:
테스트하지 않은 범위와 이유:
```

## 하지 않는 것

- 단위 테스트를 `@SpringBootTest`로 작성하지 않는다.
- 테스트를 통과시키려고 운영 코드의 접근 제한자를 넓히지 않는다.
- `Thread.sleep`으로 비동기를 기다리지 않는다.
- 기존 테스트를 삭제하거나 `@Disabled`로 끄지 않는다.
- 실행하지 않은 테스트를 통과로 보고하지 않는다.
