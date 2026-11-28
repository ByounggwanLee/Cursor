# 04-02. Spring Boot 개발 환경 설치 가이드 (macOS)

목차: [Contents.md](Contents.md)

이 문서는 Mac에서 Cursor 에이전트와 함께 Spring Boot(Java 21, Gradle)를 개발할 때 필요한 **프로그램**과 **플러그인(확장)** 설치 절차다.
Cursor 자체 설치가 아직이면 먼저 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)를 끝낸다. Windows는 [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md)를 본다.

백엔드 코딩 규칙은 `.cursor/rules/10-java21.mdc`, `20-springboot.mdc`를 따른다. 에이전트 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.
Cursor에서 앱 실행·디버깅은 [04-03-SPRINGBOOT_RUN_DEBUG.md](04-03-SPRINGBOOT_RUN_DEBUG.md)를 본다.

## 0. 전체 순서

```text
1. 이미 갖춰야 할 것 확인
2. Homebrew 확인
3. JDK 21 설치
4. Gradle (Wrapper 우선)
5. (선택) DB 클라이언트
6. Cursor 확장(플러그인) 설치
7. 프로젝트에서 동작 확인
8. 에이전트와 함께 쓸 때 확인
9. 문제 해결
```

## 1. 이미 갖춰야 할 것

| 항목 | 확인 |
| --- | --- |
| Cursor | [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md) 완료 |
| Git | `git --version` |
| Python | `python --version` (Hook용, 3.10 이상. `python` 명령이 있어야 한다) |
| 이 저장소 | 루트 폴더를 Cursor로 열고 신뢰함 |

## 2. Homebrew 확인

```bash
brew --version
```

없으면 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md) 2장을 먼저 끝낸다. 아래 JDK 설치는 Homebrew를 기준으로 한다.

## 3. JDK 21 설치

Spring Boot 3.x와 이 프로젝트 Rule은 **Java 21**을 기준으로 한다.

### 3.1 설치 여부 확인

```bash
java -version
javac -version
echo $JAVA_HOME
/usr/libexec/java_home -V
```

`java -version`에 `21`이 보이면 다음 장으로 가도 된다. 17이나 다른 메이저만 있으면 21을 추가로 설치한다.

### 3.2 설치

Eclipse Temurin 21을 권장한다.

```bash
brew install --cask temurin@21
```

설치 후 터미널을 **새로 열고** 확인한다.

```bash
/usr/libexec/java_home -V
java -version
javac -version
```

`JAVA_HOME`을 21로 고정하려면 `~/.zprofile` 또는 `~/.zshrc`에 다음을 넣는다.

```bash
export JAVA_HOME=$(/usr/libexec/java_home -v 21)
export PATH="$JAVA_HOME/bin:$PATH"
```

적용:

```bash
source ~/.zprofile
echo $JAVA_HOME
java -version
```

Cursor를 Dock에서만 실행하면 shell의 `JAVA_HOME`을 못 읽을 수 있다. 그런 경우 터미널에서 `cursor .`로 프로젝트를 열거나, Cursor의 Java Runtime 설정에서 JDK 21 경로를 직접 지정한다.

### 3.3 (선택) 여러 JDK를 쓸 때

```bash
# 설치된 JDK 목록
/usr/libexec/java_home -V

# 임시로 21 사용
export JAVA_HOME=$(/usr/libexec/java_home -v 21)
```

SDKMAN을 쓸 수도 있다. 필수는 아니다.

```bash
curl -s "https://get.sdkman.io" | bash
source "$HOME/.sdkman/bin/sdkman-init.sh"
sdk install java 21.0.5-tem
sdk use java 21.0.5-tem
```

버전 숫자는 `sdk list java`에서 확인한 뒤 맞춘다.

## 4. Gradle

전역 Gradle 설치는 **필수가 아니다**. 프로젝트의 `./gradlew`(Wrapper)를 쓴다. Wrapper가 버전과 toolchain을 고정해서 팀원 PC마다 빌드가 달라지는 일을 막는다.

```bash
chmod +x gradlew
./gradlew --version
./gradlew tasks
```

처음 실행하면 Wrapper가 배포판을 받는다. 네트워크·회사 프록시가 막히면 IT 안내를 따른다.

전역 Gradle이 꼭 필요하면:

```bash
brew install gradle
gradle -v
```

전역 버전과 Wrapper 버전이 달라도 Wrapper가 우선이다. CI와 로컬은 Wrapper만 기준으로 한다.

## 5. (선택) DB 클라이언트

로컬에 DB를 둘 때만 설치한다. H2 콘솔만 쓰면 생략해도 된다.

| 도구 | 용도 | 설치 |
| --- | --- | --- |
| DBeaver Community | 범용 SQL 클라이언트 | `brew install --cask dbeaver-community` |
| Docker Desktop | 로컬 Postgres/MySQL 컨테이너 | `brew install --cask docker` |

DB 스키마 변경·운영 데이터 변경은 `00-common`의 승인 기준을 따른다. 설치만으로 스키마를 바꾸지 않는다.

## 6. Cursor 확장(플러그인) 설치

Cursor는 VS Code와 같은 확장 UI를 쓴다. 확장은 Open VSX 기준으로 제공되므로, Marketplace에만 있는 확장은 없을 수 있다.

### 6.1 설치 방법

1. `Cmd+Shift+X`로 확장 패널을 연다.
2. 아래 이름을 검색한다.
3. **Install**을 누른다.

### 6.2 필수에 가까운 확장

| 확장 이름(검색어) | 용도 | 왜 필요한가 |
| --- | --- | --- |
| Extension Pack for Java | 언어 지원, 디버그, Maven/Gradle 연동 | `.java` 편집·실행의 기본 |
| Language Support for Java | 위 팩에 포함. 단독 검색해도 됨 | 컴파일·네비게이션 |
| Debugger for Java | 위 팩에 포함 | 브레이크포인트 디버그 |
| Gradle for Java | Gradle 프로젝트 인식 | Wrapper·task 실행 |
| Spring Boot Extension Pack | Boot 실행, application.yml 지원 | Boot 개발 편의 |
| Spring Boot Tools | 위 팩에 포함 | 프로퍼티 자동완성 |
| Spring Boot Dashboard | 위 팩에 포함 | 앱 시작·중지 UI |

### 6.3 권장 확장

| 확장 이름(검색어) | 용도 |
| --- | --- |
| Lombok Annotations Support for VS Code | `@Slf4j` 등 Lombok 사용 시 |
| XML | MyBatis mapper XML 편집 |
| YAML | `application.yml` 편집 |
| Error Lens | 컴파일·lint 오류를 줄 옆에 표시 |
| SonarQube for IDE (SonarLint) | 정적 분석 (팀에서 쓸 때만) |
| Database Client / SQLTools | SQL 실행 (DBeaver 대신 IDE 안에서 할 때) |

프로젝트에 Lombok이 없으면 Lombok 확장은 넣지 않아도 된다. 의존성 추가는 승인 전제다.

### 6.4 Java 21을 Cursor에 맞추기

1. `Cmd+Shift+P` → `Java: Configure Java Runtime`
2. **JDK 21** 경로를 선택한다.
3. 프로젝트 toolchain이 21인지 `build.gradle`의 `JavaLanguageVersion.of(21)`과 맞춘다.

JDK 경로는 보통 아래와 같다.

```bash
/usr/libexec/java_home -v 21
```

워크스페이스 설정 예 (`backend/.vscode/settings.json`이 생기면 그쪽이 우선한다):

```json
{
  "java.configuration.runtimes": [
    {
      "name": "JavaSE-21",
      "path": "/Library/Java/JavaVirtualMachines/temurin-21.jdk/Contents/Home",
      "default": true
    }
  ],
  "java.jdt.ls.java.home": "/Library/Java/JavaVirtualMachines/temurin-21.jdk/Contents/Home",
  "java.configuration.updateBuildConfiguration": "automatic"
}
```

경로는 `java_home -v 21` 출력으로 바꾼다.

### 6.5 확장 설치를 터미널로 할 때

`cursor` 명령이 PATH에 있으면:

```bash
cursor --install-extension vscjava.vscode-java-pack
cursor --install-extension vscjava.vscode-gradle
cursor --install-extension vmware.vscode-boot-dev-pack
cursor --install-extension vscjava.vscode-lombok
```

확장 ID가 Open VSX에 없으면 설치가 실패한다. 그 경우 확장 패널에서 검색해 설치한다.

## 7. 프로젝트에서 동작 확인

백엔드 폴더가 아직 없으면 Spring Initializr로 샘플만 확인할 수 있다.

1. [start.spring.io](https://start.spring.io/)를 연다.
2. Project: **Gradle - Groovy**, Language: **Java**, Spring Boot: **3.x**, Java: **21**
3. Dependencies: **Spring Web**
4. Generate 후 압축을 푼다.

```bash
cd /tmp/demo
chmod +x gradlew
./gradlew test
./gradlew bootRun
```

`http://localhost:8080`에 접속되거나 앱이 기동하면 JDK와 Gradle Wrapper는 정상이다. 확인이 끝나면 폴더를 지운다.

```bash
cd ..
rm -rf demo
```

실제 업무 프로젝트에서는:

```bash
cd ~/workspace/project/backend
chmod +x gradlew
./gradlew test
./gradlew bootRun
```

프로젝트에 없는 task는 실행하지 않는다. `./gradlew tasks`로 먼저 확인한다.

Apple Silicon에서 네이티브 이슈가 있으면:

```bash
java -version
uname -m
# arm64 여야 한다. x86_64면 Rosetta 터미널일 수 있다.
```

## 8. 에이전트와 함께 쓸 때

에이전트는 `10-java21`, `20-springboot`, `60-api` 등을 기준으로 코드를 만든다. 개발자는 아래만 맞추면 된다.

| 확인 | 방법 |
| --- | --- |
| Rule | Customize → Rules에 `10-java21`, `20-springboot`가 있다 |
| Skill | `/api-development`, `/java-code-review`, `/unit-test` 등을 쓸 수 있다 |
| 요청 | "backend에 Spring Boot 3 + Java 21 + Gradle로 시작"처럼 폴더와 스택을 말한다 |
| 검증 | 에이전트가 `./gradlew test` 결과를 보고했는지 본다 |
| Hook | 패키지·스키마 변경 명령은 확인 창이 뜰 수 있다. 내용을 보고 허용한다 |
| 의존성 | 새 라이브러리는 승인 전제다. 이유·라이선스를 검토한다 |
| PATH | Hook·터미널이 `java`/`gradlew`를 못 찾으면 `cursor .`로 프로젝트를 연다 |

에이전트에게 맡기기 좋은 요청 예:

```text
backend에 Spring Boot 3.x, Java 21, Gradle 뼈대를 만들고,
Controller-Service-Repository 계층과 공통 예외 자리까지 맞춰줘.
의존성은 승인된 것만 쓰고, gradlew test 결과까지 보고해줘.
```

## 9. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `java`를 찾을 수 없음 | PATH·JAVA_HOME 미반영 | 터미널을 다시 연다. Cursor는 `Cmd+Q` 후 `cursor .`로 연다 |
| Dock Cursor만 JDK를 못 찾음 | GUI 앱 PATH | `cursor .`로 실행하거나 Java Runtime에 경로를 직접 지정한다 |
| `Unsupported class file major version` | JDK가 프로젝트보다 낮음 | Temurin 21 설치 후 `java_home -v 21` 확인 |
| `Permission denied: ./gradlew` | 실행 권한 없음 | `chmod +x gradlew` |
| `gradlew`가 다운로드 실패 | 네트워크·프록시 | 회사 미러·프록시 설정을 확인한다 |
| Lombok이 빨간 줄 | 확장 미설치 또는 annotation processing | Lombok 확장 설치 후 Java 언어 서버 재시작 |
| Spring Boot Dashboard에 앱이 없음 | 확장 미설치 또는 프로젝트 미임포트 | Boot Extension Pack 설치 후 폴더 다시 열기 |
| 테스트만 실패 | DB·프로파일 | `application-test`와 테스트 컨테이너 설정을 확인한다 |

## 10. 완료 체크리스트

- [ ] `java -version`이 21이다
- [ ] `./gradlew --version`이 된다
- [ ] Cursor에 Extension Pack for Java, Spring Boot Extension Pack이 설치됐다
- [ ] `Java: Configure Java Runtime`에 JDK 21이 잡혀 있다
- [ ] 샘플 또는 프로젝트에서 `gradlew test` / `bootRun`이 된다
- [ ] 에이전트에게 Spring Boot 작업을 맡길 때 `10-java21`, `20-springboot` 기준으로 요청할 수 있다
