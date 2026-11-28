# 04-03. Cursor에서 Spring Boot 실행·디버깅 매뉴얼

목차: [Contents.md](Contents.md)

이 문서는 Cursor에서 Spring Boot 앱을 **실행**하고 **디버깅**하는 절차다.
JDK·확장 설치가 아직이면 먼저 OS별 문서를 끝낸다.

- Windows: [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md)
- macOS: [04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md)

코딩 규칙은 `.cursor/rules/10-java21.mdc`, `20-springboot.mdc`를 따른다.
빌드 후 Windows/macOS 배포·실행은 [05-01-DEPLOY_SPRINGBOOT_REACT.md](05-01-DEPLOY_SPRINGBOOT_REACT.md)를 본다.

## 0. 사전 확인

| 항목 | 확인 |
| --- | --- |
| JDK | `java -version`이 **21** |
| 확장 | Extension Pack for Java, Spring Boot Extension Pack |
| 프로젝트 | `backend/`(또는 Boot 모듈)에 `build.gradle`, `gradlew`/`gradlew.bat` |
| 메인 클래스 | `@SpringBootApplication`이 있는 클래스 |
| Java Runtime | `Java: Configure Java Runtime`에 JDK 21 |

명령 팔레트는 Windows `Ctrl+Shift+P`, macOS `Cmd+Shift+P`다.

## 1. 프로젝트 열기

1. Cursor에서 저장소 **루트** 또는 `backend` 폴더를 연다.
2. 처음이면 우측 하단에 Java/Gradle import 안내가 뜬다. **Yes / Import**를 고른다.
3. 상태 표시줄에 기어 아이콘·Java 버전이 보이면 언어 서버가 뜬 것이다.
4. 문제가 있으면 명령 팔레트 → `Java: Clean Java Language Server Workspace` → 재로드.

멀티 모듈이면 Boot 앱 모듈 폴더를 기준으로 아래 경로를 읽는다.

## 2. 실행 방법

아래 중 편한 방식을 쓴다. 로컬 확인은 **2.1 또는 2.2**, 스크립트·CI와 동일하게 맞출 때는 **2.3**을 권장한다.

### 2.1 메인 클래스에서 Run

1. `@SpringBootApplication` 클래스를 연다.
2. `main` 메서드 위 또는 왼쪽 여백의 **Run | Debug**에서 **Run**을 누른다.
3. 터미널/DEBUG CONSOLE에 `Started ...Application`이 보이면 기동 성공이다.
4. 기본 포트는 보통 `http://localhost:8080`이다. `application.yml`의 `server.port`를 확인한다.

중지: 디버그/실행 툴바의 ■ Stop, 또는 터미널에서 `Ctrl+C`(Windows/macOS).

### 2.2 Spring Boot Dashboard

1. 왼쪽 액티비티 바에서 **Spring Boot Dashboard** 아이콘을 연다.  
   없으면 명령 팔레트 → `Spring Boot Dashboard: Focus on Apps View`.
2. 앱 이름 옆 ▶ **Start**를 누른다.
3. 중지는 ■ **Stop**, 재시작은 새로고침/Restart(확장 UI에 따름).

프로파일이 여러 개면 Start 전에 앱 설정에서 `spring.profiles.active`를 지정한다 (3장).

### 2.3 터미널에서 Gradle Wrapper

Windows (PowerShell, `backend` 폴더):

```powershell
.\gradlew.bat bootRun
```

macOS / Linux:

```bash
chmod +x gradlew
./gradlew bootRun
```

프로파일 지정 예:

```bash
./gradlew bootRun --args='--spring.profiles.active=local'
```

Windows:

```powershell
.\gradlew.bat bootRun --args="--spring.profiles.active=local"
```

빌드만 확인:

```bash
./gradlew test
./gradlew build
```

### 2.4 실행이 안 될 때 빠른 점검

| 증상 | 확인 |
| --- | --- |
| Run이 안 보임 | Java 확장·프로젝트 import, `main` 시그니처 |
| 포트 충돌 | `8080` 사용 중 → 프로세스 종료 또는 `server.port` 변경 |
| DB 연결 실패 | `application-local.yml`·환경 변수·Docker DB |
| Bean 생성 실패 | 스택 트레이스 첫 `Caused by`를 본다 |

## 3. 실행 설정 (`launch.json`)

반복 실행·디버그에 프로파일·VM 옵션을 고정하려면 `.vscode/launch.json`을 둔다.
백엔드 모듈이 `backend`일 때 예시다. 메인 클래스·모듈 이름은 프로젝트에 맞게 바꾼다.

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "java",
      "name": "Boot: local",
      "request": "launch",
      "mainClass": "com.daniel.backend.BackendApplication",
      "projectName": "backend",
      "args": "",
      "env": {
        "SPRING_PROFILES_ACTIVE": "local"
      },
      "vmArgs": "-Dspring.profiles.active=local"
    },
    {
      "type": "java",
      "name": "Boot: test profile",
      "request": "launch",
      "mainClass": "com.daniel.backend.BackendApplication",
      "projectName": "backend",
      "vmArgs": "-Dspring.profiles.active=test"
    }
  ]
}
```

사용:

1. 왼쪽 **Run and Debug**(▶︎◀︎ 아이콘)를 연다. 단축키: Windows `Ctrl+Shift+D`, macOS `Cmd+Shift+D`.
2. 상단 드롭다운에서 `Boot: local`을 고른다.
3. ▶ 실행 또는 🐞 디버그(F5)를 누른다.

`launch.json`이 없으면 Run and Debug 뷰에서 **create a launch.json file** → Java를 골라도 된다. 생성된 항목을 위 형식에 맞게 고친다.

시크릿(비밀번호, API 키)은 `launch.json`에 넣지 않는다. 환경 변수나 로컬 전용 설정 파일을 쓰고 Git에 올리지 않는다.

## 4. 디버깅

### 4.1 브레이크포인트

1. 멈추고 싶은 코드 줄 **왼쪽 여백**을 클릭한다. 빨간 점이 브레이크포인트다.
2. 다시 클릭하면 해제된다.
3. 조건 브레이크포인트: 빨간 점을 우클릭 → **Edit Breakpoint** → 조건 예: `userId == 1`.

Controller → Service → Repository 순으로 끊으면 요청 흐름을 따라가기 좋다. 업무 규칙은 Service에 있으므로 Service에 두는 경우가 많다.

### 4.2 디버그로 시작

다음 중 하나:

| 방법 | 동작 |
| --- | --- |
| `main` 옆 **Debug** | 해당 메인으로 디버그 기동 |
| Run and Debug에서 구성 선택 후 F5 | `launch.json` 구성으로 디버그 |
| Spring Boot Dashboard | 앱의 Debug Start(지원 시) |

기동 로그에 `Started`가 나온 뒤, API를 호출하거나 테스트를 실행해야 브레이크포인트에 걸린다.

### 4.3 디버그 툴바

걸린 뒤 상단(또는 디버그 뷰) 버튼:

| 버튼 | 단축키 (Windows) | 단축키 (macOS) | 의미 |
| --- | --- | --- | --- |
| Continue | F5 | F5 | 다음 브레이크포인트까지 계속 |
| Step Over | F10 | F10 | 현재 줄 실행, 메서드 안으로 안 들어감 |
| Step Into | F11 | F11 | 메서드 안으로 들어감 |
| Step Out | Shift+F11 | Shift+F11 | 현재 메서드를 빠져나옴 |
| Restart | Ctrl+Shift+F5 | Cmd+Shift+F5 | 디버그 세션 재시작 |
| Stop | Shift+F5 | Shift+F5 | 종료 |

### 4.4 변수·와치·콜스택

디버그 중 왼쪽 **Run and Debug** 패널:

| 영역 | 용도 |
| --- | --- |
| VARIABLES | 현재 스코프 변수·필드 |
| WATCH | 표현식 등록. 예: `request.email()`, `users.size()` |
| CALL STACK | 호출 스택. 프레임을 클릭하면 그 시점 변수로 이동 |
| BREAKPOINTS | 등록된 브레이크포인트 on/off |

에디터에서 변수에 마우스를 올리면 값이 보인다. 우클릭 → **Add to Watch**.

### 4.5 디버그 콘솔에서 평가

DEBUG CONSOLE에 표현식을 입력해 현재 프레임 기준으로 평가할 수 있다.

```text
user.getEmail()
list.size()
```

상태를 바꾸는 호출은 부작용이 있으니 조회 위주로 쓴다.

### 4.6 이미 떠 있는 프로세스에 Attach

터미널에서 디버그 포트로 기동한 뒤 Cursor만 붙일 때:

```bash
./gradlew bootRun --debug-jvm
```

기본 디버그 포트는 `5005`인 경우가 많다. `launch.json`에 Attach 구성을 추가한다.

```json
{
  "type": "java",
  "name": "Attach: 5005",
  "request": "attach",
  "hostName": "localhost",
  "port": 5005
}
```

Run and Debug에서 `Attach: 5005`를 고르고 F5.

### 4.7 테스트 디버깅

1. 테스트 메서드 왼쪽 **Debug Test**를 누른다.
2. 또는 테스트 클래스 여백의 Debug.
3. 테스트 코드와 Service 구현 양쪽에 브레이크포인트를 두면 한 흐름으로 따라갈 수 있다.

터미널만 쓸 때:

```bash
./gradlew test --debug-jvm --tests com.daniel.backend.user.UserServiceTest
```

그다음 `Attach: 5005`로 붙는다. (포트·옵션은 Gradle/플러그인 버전에 따라 다를 수 있다.)

## 5. 자주 쓰는 디버그 시나리오

### 5.1 API 한 건이 400/500

1. Controller 진입 메서드에 브레이크포인트.
2. 디버그로 앱 기동 후 같은 요청을 다시 보낸다(브라우저, curl, httpie).
3. Step Over로 검증·Service 호출까지 이동.
4. Service에서 예외 직전 변수와 `CALL STACK`을 확인한다.

```bash
curl -i http://localhost:8080/api/v1/users/1
```

### 5.2 트랜잭션·DB 값이 예상과 다름

1. Service의 `@Transactional` 메서드 입구에 브레이크포인트.
2. Repository 호출 직후 반환값을 WATCH에 넣는다.
3. 필요하면 DB 클라이언트(DBeaver 등)로 같은 조건 SELECT를 비교한다.
4. N+1이 의심되면 로그에 SQL이 보이게 로컬 설정만 켠다. 운영 설정은 바꾸지 않는다.

### 5.3 보안 필터·인가

1. Security 설정·필터 체인 관련 클래스에 브레이크포인트.
2. 인증 헤더 있는 요청과 없는 요청을 비교한다.
3. 비밀번호·토큰 값은 로그와 스크린샷에 남기지 않는다.

## 6. Hot reload (선택)

의존성에 Spring Boot DevTools가 있을 때만 동작한다. **없으면 추가 전에 승인**을 받는다 (`00-common`).

- 클래스패스 변경 시 앱이 재시작되거나 LiveReload가 동작할 수 있다.
- 디버그 중 클래스 교체는 IDE의 Hot Code Replace 제한을 받는다. 안 되면 Stop 후 다시 F5.

## 7. 에이전트와 함께 쓸 때

| 상황 | 요청 예 |
| --- | --- |
| 기동 실패 로그 | "이 스택 트레이스 기준으로 bootRun 실패 원인 찾아줘. 의존성은 승인 없이 넣지 마." |
| 디버그 위치 | "이 API가 500 날 때 Service 어디에 브레이크포인트 두면 좋은지 짚어줘." |
| launch.json | "local 프로파일용 launch.json 초안 만들어줘. 시크릿은 넣지 마." |

에이전트가 서버를 띄웠다면 포트·프로파일을 보고에 남기게 하고, 사용 후 중지도 확인한다.

## 8. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 브레이크포인트가 회색·안 걸림 | 소스가 실행 중 클래스와 불일치 | `Clean Java Language Server Workspace`, 재빌드 후 디버그로 기동 |
| F5가 테스트를 실행함 | 잘못된 launch 구성 | Run and Debug 드롭다운에서 Boot 구성 선택 |
| Attach 실패 | 포트·방화벽 | `--debug-jvm` 로그의 listen 포트 확인 |
| Dashboard에 앱 없음 | 확장·import 실패 | Spring Boot Extension Pack, 폴더 다시 열기 |
| macOS에서 `./gradlew` 권한 오류 | 실행 비트 없음 | `chmod +x gradlew` |
| Windows에서 java 버전 다름 | PATH/JAVA_HOME | [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md) 2장 |

## 9. 완료 체크리스트

- [ ] Run으로 앱이 기동하고 `Started` 로그가 보인다
- [ ] `launch.json` 또는 Dashboard로 local 프로파일 실행이 된다
- [ ] 브레이크포인트를 걸고 F5 디버그 후 요청으로 멈춘다
- [ ] VARIABLES / WATCH / Step Over·Into를 쓸 수 있다
- [ ] (선택) Attach 또는 테스트 Debug가 된다
