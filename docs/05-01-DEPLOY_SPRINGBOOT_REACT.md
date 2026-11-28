# 05-01. Spring Boot · React 빌드·배포·실행 매뉴얼 (Windows / macOS)

목차: [Contents.md](Contents.md)

이 문서는 Spring Boot(백엔드)와 React(Vite 프론트)를 **빌드**한 뒤, **Windows / macOS** 머신에 배포하고 실행하는 절차다.
개발 중 실행·디버그는 다음을 본다.

- 백엔드: [04-03-SPRINGBOOT_RUN_DEBUG.md](04-03-SPRINGBOOT_RUN_DEBUG.md)
- 프론트: [03-03-REACT_RUN_DEBUG.md](03-03-REACT_RUN_DEBUG.md)

환경 설치:

- Windows JDK/Gradle: [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md)
- macOS JDK/Gradle: [04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md)
- Windows Node: [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md)
- macOS Node: [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md)

배포·운영 변경은 `.cursor/rules/90-git-delivery.mdc`, `00-common`의 **승인** 기준을 따른다. 이 문서는 **로컬·개발·검증용 PC**에 올리는 절차를 기본으로 한다. 운영 서버 배포는 승인·태그·롤백 계획이 있어야 한다.

## 0. 배포 형태 선택

프로젝트에 이미 정해진 형태가 있으면 그것을 따른다. 없으면 아래 중 하나를 팀과 정한다.

| 형태 | 구성 | 언제 쓰나 |
| --- | --- | --- |
| A. 분리 배포 (권장 기본) | Boot JAR + 정적 파일(nginx/IIS/또는 `serve`) | FE·BE 수명주기를 나누고 싶을 때 |
| B. Boot가 정적 파일 제공 | `frontend/dist`를 Boot `static`에 넣고 JAR 하나 | 단일 프로세스·단일 포트로 단순하게 갈 때 |
| C. 개발 PC만 | `java -jar` + `npm run preview` | 배포 연습·데모 |

이 매뉴얼은 **A**를 중심으로 쓰고, **B**는  Bundling 절에서 다룬다.

가정 디렉터리:

```text
project/
  backend/     # Spring Boot, gradlew
  frontend/    # React + Vite
```

패키지·포트·프로파일 이름은 프로젝트에 맞게 바꾼다.

## 1. 빌드 전 확인

| 항목 | 기준 |
| --- | --- |
| JDK | 21 (`java -version`) |
| Node | LTS (`node -v`) |
| Git | 배포할 태그 또는 커밋이 명확함. 예: `v1.0.0` |
| 설정 | 배포용 `application-{profile}.yml` / 환경 변수. 시크릿은 파일에 커밋하지 않음 |
| DB | 스키마 변경 여부, 마이그레이션·롤백 가능 여부 |
| 승인 | 운영이면 승인자·롤백 방법 문서화 (`90-git-delivery`) |

```bash
git status
git describe --tags --always
```

## 2. React 빌드

프론트 폴더에서:

```bash
cd frontend
npm ci
npm run lint
npm run test
npm run build
```

`npm ci`는 lock 파일 기준 설치다. lock이 없거나 로컬만이면 `npm install`을 쓴다. 없는 스크립트(`lint`/`test`)는 건너뛴다.

성공 시 보통 산출물:

```text
frontend/dist/
  index.html
  assets/...
```

빌드 시 API 주소가 필요하면 팀 방식에 맞춘다.

| 방식 | 예 | 주의 |
| --- | --- | --- |
| 상대 경로 + 리버스 프록시 | `fetch('/api/...')` | 배포 서버에서 `/api` → Boot로 프록시 |
| 환경 변수 | `VITE_API_BASE_URL=https://api.example.com` | 빌드 시점에 박힌다. 환경마다 다시 빌드 |

```bash
# 예: 스테이징 API를 넣고 빌드
# Windows PowerShell
$env:VITE_API_BASE_URL="http://localhost:8080"
npm run build

# macOS / Linux
VITE_API_BASE_URL=http://localhost:8080 npm run build
```

`dist/`는 Git에 올리지 않는다 (`90-git-delivery`).

## 3. Spring Boot 빌드

백엔드 폴더에서:

```bash
cd backend
./gradlew clean test bootJar
```

Windows:

```powershell
cd backend
.\gradlew.bat clean test bootJar
```

성공 시 보통 산출물:

```text
backend/build/libs/
  backend-0.0.1-SNAPSHOT.jar   # 이름은 build.gradle에 따름
```

실행에 쓰는 건 **일반 jar가 아니라** `bootJar`로 만든 실행 가능 JAR다. `-plain.jar`가 있으면 그것은 라이브러리용이라 `java -jar`로 기동하지 않는다.

프로파일·DB URL은 JAR 안에 시크릿을 넣지 말고 실행 시 주입한다 (5장).

### 3.1 (선택) 형태 B — 정적 파일을 JAR에 포함

1. `npm run build`로 `frontend/dist` 생성
2. `dist` 내용을 Boot 정적 경로로 복사. 예:

```text
backend/src/main/resources/static/
```

또는 Gradle 복사 태스크를 프로젝트에 두고 CI에서만 수행한다. **승인된 빌드 스크립트**가 있으면 그것을 쓴다.

3. `./gradlew bootJar` 다시 실행
4. SPA 라우팅이면 Boot에서 `index.html` 포워드 설정이 필요할 수 있다. 없으면 새로고침 시 404가 난다.

형태 A를 쓰면 이 절은 건너뛴다.

## 4. 배포 묶음 만들기

빌드 PC에서 배포 디렉터리를 만든다.

```text
release-v1.0.0/
  app.jar                 # bootJar 결과물 이름 정리
  web/                    # frontend/dist 내용
  config/
    application-local.yml # 또는 .env.example만 (시크릿 제외)
  scripts/
    start-windows.ps1
    start-mac.sh
    stop-windows.ps1
    stop-mac.sh
  README.txt              # 버전, 프로파일, 포트, 헬스 URL
```

복사 예:

```bash
# macOS / Linux / Git Bash
VERSION=v1.0.0
mkdir -p release-$VERSION/{web,config,scripts}
cp backend/build/libs/*-SNAPSHOT.jar release-$VERSION/app.jar
# plain jar가 같이 있으면 boot jar만 골라 복사한다
cp -R frontend/dist/. release-$VERSION/web/
```

Windows PowerShell:

```powershell
$Version = "v1.0.0"
New-Item -ItemType Directory -Force -Path release-$Version/web, release-$Version/config, release-$Version/scripts
Copy-Item backend\build\libs\*.jar release-$Version\app.jar
# plain jar가 복사됐다면 실행용 boot jar만 남긴다
Copy-Item -Recurse frontend\dist\* release-$Version\web\
```

이 폴더를 zip으로 묶거나, 공유 디스크·내부 아티팩트 저장소로 옮긴다.

```bash
zip -r release-v1.0.0.zip release-v1.0.0
```

```powershell
Compress-Archive -Path release-v1.0.0 -DestinationPath release-v1.0.0.zip
```

## 5. 실행 설정 (공통)

대상 머신에 **JDK 21**이 있어야 JAR가 뜬다. 프론트를 `nginx` 없이 간단히 띄울 때만 Node가 필요하다.

| 변수·옵션 | 예 | 설명 |
| --- | --- | --- |
| `SPRING_PROFILES_ACTIVE` | `local`, `staging` | 프로파일 |
| `SERVER_PORT` | `8080` | HTTP 포트 |
| `JAVA_OPTS` | `-Xms256m -Xmx512m` | 힙 등 |
| 외부 설정 | `--spring.config.additional-location=./config/` | JAR 옆 설정 |

```bash
java -jar app.jar --spring.profiles.active=local --server.port=8080
```

시크릿은 환경 변수나 배포 머신 로컬 파일만 쓰고, zip·Git에 넣지 않는다.

헬스 확인(프로젝트가 Actuator를 쓰면):

```text
http://localhost:8080/actuator/health
```

없으면 팀에서 정한 API 한 건으로 확인한다.

## 6. Windows에 배포·실행

### 6.1 대상 PC 준비

1. JDK 21 설치 ([04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md))
2. (형태 A + Node 정적 서버) Node LTS 설치
3. (형태 A + IIS) IIS와 정적 콘텐츠 역할. IT 정책에 따름
4. zip을 `C:\apps\myapp\v1.0.0\` 등으로 압축 해제

```powershell
java -version
# Node로 정적 서빙할 때만
node -v
```

### 6.2 백엔드 실행

```powershell
cd C:\apps\myapp\v1.0.0
$env:SPRING_PROFILES_ACTIVE = "local"
$env:JAVA_OPTS = "-Xms256m -Xmx512m"
java $env:JAVA_OPTS.Split(" ") -jar app.jar --spring.config.additional-location=./config/
```

`JAVA_OPTS` 분해가 번거로우면:

```powershell
java -Xms256m -Xmx512m -jar app.jar --spring.profiles.active=local --spring.config.additional-location=file:./config/
```

백그라운드(간단):

```powershell
Start-Process -FilePath "java" `
  -ArgumentList "-Xms256m","-Xmx512m","-jar","app.jar","--spring.profiles.active=local" `
  -RedirectStandardOutput ".\logs\stdout.log" `
  -RedirectStandardError ".\logs\stderr.log" `
  -WindowStyle Hidden
```

`logs` 폴더를 먼저 만든다. 운영에서는 Windows Service(NSSM, WinSW 등)를 **승인된 방식**으로만 등록한다.

### 6.3 프론트 실행 (형태 A)

**옵션 1 — `serve` (데모·검증)**

```powershell
cd C:\apps\myapp\v1.0.0\web
npx --yes serve -s . -l 4173
```

`-s`는 SPA 폴백이다. 브라우저: `http://localhost:4173`

**옵션 2 — IIS**

1. `web` 폴더를 사이트 실제 경로로 지정
2. URL Rewrite로 SPA 폴백(없으면 직접 라우트 새로고침 시 404)
3. `/api`는 ARR 또는 리버스 프록시로 `http://localhost:8080`에 연결

IIS·방화벽 규칙은 회사 IT 절차를 따른다.

**옵션 3 — 형태 B**

JAR만 기동하면 된다. 브라우저: `http://localhost:8080`

### 6.4 Windows 중지

```powershell
# 포트로 프로세스 찾아 종료 (예: 8080)
Get-NetTCPConnection -LocalPort 8080 -ErrorAction SilentlyContinue |
  Select-Object -ExpandProperty OwningProcess -Unique |
  ForEach-Object { Stop-Process -Id $_ -Force }
```

프론트 `4173`도 같은 방식으로 종료한다.

### 6.5 (참고) 시작 스크립트 예 `start-windows.ps1`

```powershell
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot\..
New-Item -ItemType Directory -Force -Path .\logs | Out-Null
$env:SPRING_PROFILES_ACTIVE = "local"
Start-Process java -ArgumentList "-Xms256m","-Xmx512m","-jar","app.jar","--spring.profiles.active=local" `
  -RedirectStandardOutput ".\logs\boot.out.log" -RedirectStandardError ".\logs\boot.err.log" -WindowStyle Hidden
Write-Host "Backend starting. Check logs\\boot.out.log"
```

## 7. macOS에 배포·실행

### 7.1 대상 Mac 준비

1. JDK 21 설치 ([04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md))
2. (형태 A + Node 정적 서버) Node LTS
3. (형태 A + nginx) `brew install nginx` 등. 회사 표준이 있으면 그것을 우선
4. zip을 `~/apps/myapp/v1.0.0/` 등으로 압축 해제

```bash
java -version
node -v   # Node 서빙할 때만
```

### 7.2 백엔드 실행

```bash
cd ~/apps/myapp/v1.0.0
export SPRING_PROFILES_ACTIVE=local
export JAVA_OPTS="-Xms256m -Xmx512m"
nohup java $JAVA_OPTS -jar app.jar \
  --spring.profiles.active=local \
  --spring.config.additional-location=file:./config/ \
  > logs/boot.out.log 2> logs/boot.err.log &
echo $! > logs/boot.pid
```

```bash
mkdir -p logs
```

운영·상시 기동은 `launchd` plist를 **승인된 방식**으로만 등록한다.

### 7.3 프론트 실행 (형태 A)

**옵션 1 — `serve`**

```bash
cd ~/apps/myapp/v1.0.0/web
npx --yes serve -s . -l 4173
```

**옵션 2 — nginx**

1. `root`를 `.../web`으로 지정
2. `try_files $uri /index.html;` 로 SPA 폴백
3. `location /api/` → `http://127.0.0.1:8080/` 프록시

**옵션 3 — 형태 B**

JAR만 기동. `http://localhost:8080`

### 7.4 macOS 중지

```bash
kill "$(cat ~/apps/myapp/v1.0.0/logs/boot.pid)"
# 또는
lsof -ti tcp:8080 | xargs kill
lsof -ti tcp:4173 | xargs kill
```

### 7.5 (참고) 시작 스크립트 예 `start-mac.sh`

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p logs
export SPRING_PROFILES_ACTIVE=local
nohup java -Xms256m -Xmx512m -jar app.jar \
  --spring.profiles.active=local \
  > logs/boot.out.log 2> logs/boot.err.log &
echo $! > logs/boot.pid
echo "Backend PID $(cat logs/boot.pid)"
```

```bash
chmod +x scripts/start-mac.sh scripts/stop-mac.sh
```

## 8. 배포 후 확인

| 순서 | 확인 | 통과 기준 |
| --- | --- | --- |
| 1 | 프로세스 | `java`가 JAR를 들고 있음 |
| 2 | 헬스/API | HTTP 200 또는 팀 기준 |
| 3 | 프론트 | 로그인·메인 화면 로드 |
| 4 | 연동 | 브라우저에서 API 호출 성공 (Network) |
| 5 | 로그 | 기동 오류·반복 스택 없음 |

```bash
curl -i http://localhost:8080/actuator/health
curl -i http://localhost:4173/
```

Windows PowerShell:

```powershell
Invoke-WebRequest -Uri http://localhost:8080/actuator/health -UseBasicParsing
Invoke-WebRequest -Uri http://localhost:4173/ -UseBasicParsing
```

## 9. 롤백 (검증·로컬)

1. 새 버전 프로세스를 중지한다 (6.4 / 7.4).
2. 이전 `release-vX.Y.Z` 폴더로 이동한다.
3. 같은 방식으로 JAR·웹을 기동한다.
4. DB 마이그레이션이 있었으면 **앱 롤백만으로 부족**할 수 있다. 롤백 SQL·승인 여부를 먼저 확인한다.

운영 롤백은 `90-git-delivery` 배포 요청 형식의 **롤백 방법**을 그대로 실행한다.

## 10. 운영 배포 시 체크 (승인 필수)

```text
대상 환경:
배포 버전:
변경 요약:
DB 변경: 있음/없음 (있으면 적용·롤백 SQL)
롤백 방법:
승인자:
```

- AI·개발자는 승인 없이 운영 배포·운영 설정·운영 데이터를 변경하지 않는다.
- 방화벽, HTTPS 인증서, 서비스 계정은 IT·인프라 절차를 따른다.
- 이 매뉴얼의 `npx serve`·간단 `nohup`은 **검증용**이다. 운영은 회사 표준(IIS, nginx, systemd/launchd, 컨테이너 등)을 쓴다.

## 11. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `UnsupportedClassVersionError` | JDK 미달 | 대상 머신에 JDK 21 |
| `Address already in use` | 포트 점유 | 프로세스 종료 또는 포트 변경 |
| 프론트만 되고 API 실패 | CORS·잘못된 API URL·백엔드 미기동 | 프록시/`VITE_API_BASE_URL`·Boot 로그 |
| SPA 새로고침 404 | 폴백 미설정 | `serve -s` 또는 nginx `try_files` / IIS Rewrite |
| 설정이 안 먹음 | 프로파일·경로 | `--spring.profiles.active`, `additional-location` |
| Windows에서 jar 이름이 둘 | plain + boot | `*-plain.jar` 제외하고 boot jar만 실행 |
| macOS Gatekeeper | 미서명 바이너리 | 회사 배포 정책에 따라 허용·서명 |

## 12. 완료 체크리스트

- [ ] `frontend`: `npm run build`로 `dist` 생성
- [ ] `backend`: `gradlew bootJar`로 실행 JAR 생성
- [ ] 배포 묶음(zip)에 jar·web·config(시크릿 제외)·버전 메모
- [ ] 대상 OS에 JDK 21 설치
- [ ] Windows 또는 Mac에서 JAR 기동·헬스 확인
- [ ] 형태 A면 정적 파일 서빙·API 연동 확인 / 형태 B면 단일 포트 확인
- [ ] 운영이면 승인·태그·롤백·배포 후 확인까지 완료
