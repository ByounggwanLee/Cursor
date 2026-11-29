> Cursor Rule 반영: `.cursor/rules/65-fe-be-naming-match.mdc` (연관: `30-react`, `60-api`, `00-common`).
> 응답 래퍼·페이징·오류 코드는 `60-api`(`ApiResponse`의 `success`·`message`·`data`·`error`·`timestamp`·`path`, `PageResponse`)를 우선한다.

React와 Spring Boot 간의 호출 프로그램 Naming Match는 **Frontend(React)의 API 호출명과 Backend(Spring Boot)의 Controller URL, Method, DTO 명명 규칙을 표준화하여 일관성 있게 매핑하는 방법**으로 관리하는 것이 좋습니다.

Java 21 + Spring Boot + React 기반 프로젝트라면 다음과 같은 표준을 권장합니다.

# 1\. Naming Match 기본 구조

React에서 Spring Boot를 호출할 때 다음 4가지 항목을 일치시키는 것이 핵심입니다.

| 구분 | React | Spring Boot |
|--------|--------|--------|
| API URL | API URL | \@RequestMapping |
| 호출 기능명 | API Function | Controller Method |
| Request | Request DTO | Request DTO |
| Response | Response DTO | Response DTO |

**전체 호출 구조**

**React Component**

UserList.jsx

**React API Service**

userApi.js / getUserList()

**Spring Boot Controller**

UserController.java / getUserList()

**Spring Boot Service**

UserService.java / getUserList()

# 2\. Naming 표준 권장안

## 2.1 파일명 Naming

| 구분 | Naming 규칙 | 예시 |
|--------|--------|--------|
| React Component | PascalCase | UserList.jsx |
| React API 파일 | camelCase + Api | userApi.js |
| React Hook | camelCase + use | useUserList.js |
| Java Controller | PascalCase + Controller | UserController.java |
| Java Service | PascalCase + Service | UserService.java |
| Java Repository | PascalCase + Repository | UserRepository.java |
| Request DTO | PascalCase + Request | UserListRequest.java |
| Response DTO | PascalCase + Response | UserListResponse.java |

## 2.2 API URL Naming

REST API 규칙을 기준으로 URL은 소문자 kebab-case 또는 복수형 리소스 명칭을 사용합니다.

| 기능 | HTTP Method | URL |
|--------|--------|--------|
| 사용자 목록 조회 | GET | /api/v1/users |
| 사용자 상세 조회 | GET | /api/v1/users/ |
| 사용자 등록 | POST | /api/v1/users |
| 사용자 수정 | PUT | /api/v1/users/ |
| 사용자 삭제 | DELETE | /api/v1/users/ |
| 사용자 검색 | POST | /api/v1/users/search |

권장사항\:

- URL은 소문자 사용
- 리소스는 명사 사용
- URL에 get, insert, update 등의 동사 사용 지양
- API 버전 명시
- 단어 구분은 하이픈 사용

## 2.3 Method Naming

React와 Java의 Method 이름은 동일한 의미를 갖도록 통일합니다.

| 업무 기능 | React Function | Java Method |
|--------|--------|--------|
| 목록 조회 | getUserList | getUserList |
| 상세 조회 | getUserDetail | getUserDetail |
| 등록 | createUser | createUser |
| 수정 | updateUser | updateUser |
| 삭제 | deleteUser | deleteUser |
| 검색 | searchUser | searchUser |
| 상태 변경 | changeUserStatus | changeUserStatus |

단, Java와 React의 언어별 관례를 고려하여 camelCase를 공통 적용합니다.

# 3\. 실제 개발 코드 예제

사용자 목록 조회 기능을 예제로 살펴보겠습니다.

## 3.1 React API Service

파일: `userApi.js`

```
import axios from 'axios';

const API_URL = '/api/v1/users';

export const getUserList = async (params) => {
  const response = await axios.get(API_URL, {
    params
  });

  return response.data;
};

export const getUserDetail = async (userId) => {
  const response = await axios.get(`${API_URL}/${userId}`);

  return response.data;
};

export const createUser = async (request) => {
  const response = await axios.post(API_URL, request);

  return response.data;
};

export const updateUser = async (userId, request) => {
  const response = await axios.put(
    `${API_URL}/${userId}`,
    request
  );

  return response.data;
};

export const deleteUser = async (userId) => {
  const response = await axios.delete(`${API_URL}/${userId}`);

  return response.data;
};
```



## 3.2 Spring Boot Controller

파일: `UserController.java`

```
@RestController
@RequestMapping("/api/v1/users")
@RequiredArgsConstructor
public class UserController {

    private final UserService userService;

    @GetMapping
    public UserListResponse getUserList(
            @ModelAttribute UserListRequest request) {

        return userService.getUserList(request);
    }

    @GetMapping("/{userId}")
    public UserDetailResponse getUserDetail(
            @PathVariable Long userId) {

        return userService.getUserDetail(userId);
    }

    @PostMapping
    public UserCreateResponse createUser(
            @RequestBody UserCreateRequest request) {

        return userService.createUser(request);
    }

    @PutMapping("/{userId}")
    public UserUpdateResponse updateUser(
            @PathVariable Long userId,
            @RequestBody UserUpdateRequest request) {

        return userService.updateUser(userId, request);
    }

    @DeleteMapping("/{userId}")
    public void deleteUser(
            @PathVariable Long userId) {

        userService.deleteUser(userId);
    }
}
```



## 3.3 Request / Response DTO

React와 Java DTO의 필드명은 동일하게 유지합니다.

React Request\:

```
const request = {
  userName: '홍길동',
  departmentCode: 'IT001',
  pageNumber: 1,
  pageSize: 20
};
```



Java Request DTO\:

```
@Getter
@Setter
public class UserListRequest {

    private String userName;

    private String departmentCode;

    private Integer pageNumber;

    private Integer pageSize;
}
```



Java Response DTO\:

```
@Getter
@Builder
public class UserListResponse {

    private List<UserDto> users;

    private Integer totalCount;

    private Integer pageNumber;

    private Integer pageSize;
}
```



**중요\:** JSON 직렬화 시 React와 Java 간 필드명을 동일하게 유지하는 것이 좋습니다. Java의 camelCase와 Jackson의 기본 JSON 변환 규칙을 활용하면 별도 변환 없이 사용할 수 있습니다.

# 4\. React ↔ Spring Boot Naming Match 표준표

실제 프로젝트 개발 표준에 적용할 수 있는 권장 기준입니다.

| 항목 | 표준 규칙 | 예시 |
|--------|--------|--------|
| URL | 소문자 복수형 | /users |
| URL Version | v숫자 | /api/v1 |
| Component | PascalCase | UserList |
| API Function | camelCase | getUserList |
| Java Controller | PascalCase | UserController |
| Java Method | camelCase | getUserList |
| Request DTO | PascalCase + Request | UserListRequest |
| Response DTO | PascalCase + Response | UserListResponse |
| JSON Field | camelCase | userName |
| Java Field | camelCase | userName |
| 상수 | UPPER\_SNAKE\_CASE | API\_BASE\_URL |

# 5\. Naming Match 품질점검 규칙

프로젝트 품질점검 시 다음 항목을 추가하는 것을 추천합니다.

| No | 점검 항목 | 점검 기준 |
|--------|--------|--------|
| 1 | API URL 일치 | React URL과 Controller Mapping 일치 |
| 2 | HTTP Method 일치 | GET/POST/PUT/DELETE 일치 |
| 3 | Function Naming | React와 Java Method 의미 일치 |
| 4 | Request DTO | React Request와 Java DTO 필드 일치 |
| 5 | Response DTO | React 응답 사용 필드와 Java Response 일치 |
| 6 | JSON Naming | camelCase 통일 |
| 7 | API Version | 버전 정책 준수 |
| 8 | 중복 API | 동일 기능의 중복 URL 방지 |
| 9 | 미사용 API | 호출되지 않는 Controller 탐지 |
| 10 | API 문서 | OpenAPI 명세와 실제 구현 일치 |

# 6\. 자동 Naming Match 검증 방법

개발 규모가 커지면 사람이 직접 비교하는 것보다 자동화하는 것이 좋습니다.

**권장 자동 검증 아키텍처**

**React Source Code**

API Service / Axios 호출 정보

**API Specification**

OpenAPI / Swagger JSON

**Spring Boot API**

Controller / DTO / Mapping

**Naming Match Checker**

URL / Method / Request / Response 자동 비교

(PASS)

일치 항목

(FAIL)

불일치 항목

자동화에 활용할 수 있는 기술은 다음과 같습니다.

- React: Axios 호출 코드 분석, TypeScript 타입 검사
- Spring Boot: Springdoc OpenAPI
- API 명세: OpenAPI JSON
- 자동 비교: Node.js 또는 Python
- CI/CD: GitLab Pipeline 품질점검 단계

---

# 7\. 최종 권장 개발 표준

제가 권장하는 방식은 다음과 같습니다.

1. URL은 REST API 규칙을 적용합니다.
2. React API Function과 Java Service Method는 동일한 업무 명칭을 사용합니다.
3. React JSON 필드와 Java DTO 필드는 camelCase로 통일합니다.
4. Request / Response DTO를 명확하게 분리합니다.
5. OpenAPI 명세를 기준으로 React와 Spring Boot 간 자동 검증합니다.
6. Cursor Rule에 Naming Match 규칙을 등록하여 코드 생성 단계부터 강제합니다.

**추가로 한 가지 중요한 설계 포인트가 있습니다.**

React와 Spring Boot 간 Naming Match는 단순히 메서드 이름만 일치시키는 것보다 `API ID + HTTP Method + URL + Request/Response Schema`를 기준으로 관리하는 것이 더 안정적입니다.

예를 들어 API ID를 `USER-001`로 정의하고 React와 Spring Boot 양쪽에서 동일한 API ID를 참조하도록 하면 대규모 프로젝트에서도 추적하기 쉽습니다.

이 기준을 바탕으로 **Cursor의 Common / React / Spring Boot Rule에 적용할 수 있는 Naming Match 상세 규칙 파일**까지 만들어 드릴 수 있습니다.