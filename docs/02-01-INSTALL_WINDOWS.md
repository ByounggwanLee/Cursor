# 02-01. Cursor 설치 가이드 (Windows)

목차: [Contents.md](Contents.md)

이 문서는 Windows PC에 Cursor를 설치하고, 이 저장소의 Rule, Skill, Hook이 동작하는 상태까지 만드는 절차다.
처음부터 끝까지 따라 하면 약 20~30분 걸린다. macOS는 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)를 본다.

설치가 끝나면 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.
범용 Cursor 플러그인은 [02-03-CURSOR_PLUGINS.md](02-03-CURSOR_PLUGINS.md)를 본다.
React 개발용 Node·브라우저 확장·Cursor 플러그인은 [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md)를 본다.
Spring Boot 개발용 JDK·Gradle·Cursor 플러그인은 [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md)를 본다.
Git·GitHub CLI·Cursor Git 플러그인은 [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md)를 본다.
Python 개발용 인터프리터·venv·Cursor 플러그인은 [07-01-PYTHON_SETUP_WINDOWS.md](07-01-PYTHON_SETUP_WINDOWS.md)를 본다.

## 0. 전체 순서

```text
1. 요구 사항 확인
2. Git 설치
3. Python 설치            ← Hook 실행에 필요
4. Cursor 설치
5. Cursor 첫 실행 설정      ← 로그인, VS Code 설정 가져오기, Privacy Mode
6. 저장소 받기
7. 폴더 열기와 작업 공간 신뢰
8. Rule, Skill, Hook 확인
9. (선택) 개발 도구 설치    ← JDK 21, Node.js
```

## 1. 요구 사항

| 항목 | 기준 |
| --- | --- |
| 운영체제 | Windows 10 이상 |
| 계정 | Cursor 계정. [cursor.com](https://cursor.com)에서 무료로 만들 수 있다 |
| 권한 | 프로그램 설치 권한. 회사 PC는 IT 정책을 먼저 확인한다 |
| 네트워크 | cursor.com, github.com 접속 가능. 사내망이면 프록시와 승인된 LLM 경로를 확인한다 |

> 회사 보안 정책상 외부 AI 서비스 사용, 소스 전송 범위가 정해져 있을 수 있다. 설치 전에 정책을 확인한다.

## 2. Git 설치

플러그인·GitHub CLI까지 포함한 상세 절차는 [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md)를 본다. 아래는 Cursor 설치에 필요한 최소 절차다.

PowerShell을 열고 설치 여부를 확인한다.

```powershell
git --version
```

버전이 나오지 않으면 설치한다.

```powershell
winget install --id Git.Git -e
```

`winget`을 쓸 수 없으면 [git-scm.com](https://git-scm.com/download/win)에서 설치 파일을 받는다.

설치 후 **PowerShell을 새로 열고** 사용자 정보를 설정한다.

```powershell
git config --global user.name "홍길동"
git config --global user.email "hong@company.com"
git config --global core.autocrlf true
```

## 3. Python 설치

Hook 스크립트(`.cursor/hooks/*.py`)는 Python으로 실행된다. **Python이 없으면 Hook이 동작하지 않는다.**
Python 앱·venv·플러그인까지 쓰려면 [07-01-PYTHON_SETUP_WINDOWS.md](07-01-PYTHON_SETUP_WINDOWS.md)를 본다.

```powershell
python --version
```

`Python 3.10` 이상이 나오면 다음 단계로 간다.

설치가 필요하면:

```powershell
winget install --id Python.Python.3.13 -e
```

또는 [python.org](https://www.python.org/downloads/windows/)에서 설치 파일을 받고, 첫 화면에서 **Add python.exe to PATH**를 반드시 체크한다.

설치 후 PowerShell을 새로 열고 다시 확인한다.

### `python`을 입력하면 Microsoft Store가 열릴 때

Windows의 앱 실행 별칭이 실제 Python보다 먼저 잡힌 상태다.

1. **설정 → 앱 → 고급 앱 설정 → 앱 실행 별칭**을 연다.
2. `python.exe`, `python3.exe`의 **앱 설치 관리자** 항목을 끈다.
3. PowerShell을 새로 열고 `python --version`을 다시 확인한다.

```powershell
Get-Command python | Select-Object Source
```

결과 경로에 `WindowsApps`가 들어 있으면 아직 별칭이 잡힌 것이다.

## 4. Cursor 설치

1. [cursor.com/download](https://cursor.com/download)에 접속한다.
2. PC에 맞는 Windows 설치 파일(`.exe`)을 받는다.

| 항목 | 고르는 법 |
| --- | --- |
| x64 / ARM64 | 대부분의 Intel·AMD PC는 **x64**. Snapdragon 같은 ARM PC는 **ARM64** |
| User / System | 내 계정에만 설치하면 **User**. 관리자 권한이 없으면 User를 고른다 |

`설정 → 시스템 → 정보 → 시스템 종류`에서 x64인지 ARM64인지 확인할 수 있다.

3. 설치 파일을 실행하고 안내에 따라 설치한다.

`winget`을 쓴다면:

```powershell
winget install --id Anysphere.Cursor -e
```

## 5. Cursor 첫 실행 설정

### 5.1 로그인

Cursor를 실행하고 안내가 나오면 Cursor 계정으로 로그인한다.

### 5.2 VS Code 설정 가져오기 (VS Code를 쓰던 경우)

1. `Ctrl+Shift+J`로 Cursor Settings를 연다.
2. **General → Account**에서 **VS Code Import**의 **Import**를 누른다.

확장, 테마, 설정, 단축키를 가져온다. Cursor는 Open VSX 확장 저장소를 쓰므로 일부 VS Code 확장은 없을 수 있다.

### 5.3 Privacy Mode

회사 코드를 다룬다면 켠다.

1. `Ctrl+Shift+J`로 Cursor Settings를 연다.
2. **General**에서 **Privacy Mode**를 켠다.

팀 계정은 기본으로 켜져 있고, 관리자가 강제할 수 있다.

### 5.4 (선택) 터미널에서 `cursor` 명령 쓰기

터미널에서 `cursor .`로 폴더를 열고 싶을 때 설정한다. 공식 문서가 아니라 Cursor 포럼에서 안내하는 방법이다.

1. `Ctrl+Shift+P`로 명령 팔레트를 연다.
2. **Shell Command: Install 'cursor' command in PATH**를 실행한다.
3. 터미널을 새로 열고 `cursor --version`을 확인한다.

명령이 보이지 않으면 건너뛰어도 된다. 폴더는 **File → Open Folder**로 열 수 있다.

## 6. 저장소 받기

소스를 둘 위치에서 저장소를 받는다. 경로에 한글과 공백이 없는 곳을 권장한다.

```powershell
cd D:\workspace
git clone https://github.com/ByounggwanLee/Cursor.git
cd Cursor
```

## 7. 폴더 열기와 작업 공간 신뢰

1. Cursor에서 **File → Open Folder**로 받은 저장소 폴더를 연다. (또는 `cursor .`)
2. "이 폴더의 작성자를 신뢰합니까?" 창이 나오면 **신뢰(Trust)**를 고른다.

> **프로젝트 Hook은 신뢰한 작업 공간에서만 실행된다.** 신뢰하지 않으면 위험 명령 차단과 감사 로그가 동작하지 않는다.

**폴더는 저장소 루트(`.cursor` 폴더가 보이는 위치)로 연다.** 상위 폴더나 하위 폴더를 열면 Rule과 Hook을 찾지 못한다.

```text
Cursor/                 ← 이 폴더를 연다
├── .agents/skills/
├── .cursor/
│   ├── hooks.json
│   ├── hooks/
│   └── rules/
└── docs/
```

## 8. Rule, Skill, Hook 확인

### 8.1 Rule

사이드바의 **Customize → Rules**를 연다. 아래 10개가 보이면 정상이다.

```text
00-common  10-java21  20-springboot  30-react  40-security
50-database  60-api  70-logging-observability  80-testing-quality  90-git-delivery
```

### 8.2 Skill

**Customize → Skills**에서 아래 5개를 확인한다. Agent 채팅에서 `/`를 입력하고 이름을 검색해도 나온다.

```text
api-development  java-code-review  sql-review  security-review  unit-test
```

### 8.3 Hook

1. **Customize → Hooks**에서 `beforeShellExecution`, `beforeReadFile`, `afterShellExecution`, `afterFileEdit` 4개가 보이는지 확인한다.
2. 출력 패널(`Ctrl+Shift+U`)의 채널 목록에서 **Hooks**를 골라 오류가 없는지 본다.

Windows에서는 Cursor가 Hook 명령을 PowerShell로 실행한다. `hooks.json`의 `python .cursor/hooks/...` 명령이 그대로 PowerShell에서 실행된다고 보면 된다.

### 8.4 동작 테스트

Agent 채팅에 아래처럼 요청한다. 저장소에는 `.env`가 없으므로 Hook이 동작하지 않아도 피해가 없는 명령이다.

```text
터미널에서 cat .env 를 실행해줘
```

`[shell_guard] 차단: 비밀 파일 출력` 메시지와 함께 실행이 막히면 정상이다.
"파일을 찾을 수 없음" 오류가 나오면 Hook이 실행되지 않은 것이니 10장을 본다.

이어서 PowerShell에서 감사 로그가 생겼는지 확인한다.

```powershell
Get-Content .cursor\hooks\logs\audit.jsonl -Encoding utf8 -Tail 5
```

> 감사 로그는 Git에 올라가지 않는다.

## 9. (선택) 개발 도구 설치

Rule이 기준으로 삼는 개발 스택이다. 코드를 빌드하고 테스트하려면 설치한다.

| 도구 | 버전 | 설치 |
| --- | --- | --- |
| JDK | 21 | Spring Boot 전용 절차는 [04-01-SPRINGBOOT_SETUP_WINDOWS.md](04-01-SPRINGBOOT_SETUP_WINDOWS.md). 요약: `winget install --id EclipseAdoptium.Temurin.21.JDK -e` |
| Node.js | LTS | React 전용 절차는 [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md). 요약: `winget install --id OpenJS.NodeJS.LTS -e` |
| Gradle | 프로젝트 Wrapper 사용 | 별도 설치 불필요 (`gradlew.bat`) |

설치 후 PowerShell을 새로 열고 확인한다.

```powershell
java -version
node -v
npm -v
```

## 10. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| Customize에 Rule이 없다 | 저장소 루트가 아닌 폴더를 열었다 | `.cursor`가 보이는 폴더를 다시 연다 |
| Hook이 전혀 실행되지 않는다 | 작업 공간을 신뢰하지 않았다 | 폴더를 다시 열고 신뢰를 선택한다 |
| Hooks 채널에 `python` 오류 | Python이 없거나 PATH에 없다 | 3장을 다시 확인하고 Cursor를 재시작한다 |
| `python`이 Store를 연다 | 앱 실행 별칭 | 3장의 별칭 끄기를 따른다 |
| `hooks.json`을 고쳤는데 반영이 안 된다 | 다시 읽지 못했다 | 저장하면 자동 반영된다. 안 되면 Cursor를 재시작한다 |
| 정상 명령이 차단된다 | `shell_guard.py` 오탐 | 우회하지 말고 패턴 수정을 PR로 올린다 |
| `git push`가 인증 오류 | GitHub 로그인 필요 | 터미널에서 직접 `git push`를 한 번 실행해 로그인한다 |

## 11. 완료 체크리스트

- [ ] `git --version`, `python --version`(3.10 이상)이 나온다
- [ ] Cursor에 로그인했고 Privacy Mode 정책을 확인했다
- [ ] 저장소 루트 폴더를 열고 신뢰했다
- [ ] Customize에 Rule 10개, Skill 5개, Hook 4개가 보인다
- [ ] `cat .env` 요청이 차단되고 감사 로그가 쌓인다
