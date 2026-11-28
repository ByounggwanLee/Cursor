# 02-02. Cursor 설치 가이드 (macOS)

목차: [Contents.md](Contents.md)

이 문서는 Mac에 Cursor를 설치하고, 이 저장소의 Rule, Skill, Hook이 동작하는 상태까지 만드는 절차다.
처음부터 끝까지 따라 하면 약 20~30분 걸린다. Windows는 [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)를 본다.

설치가 끝나면 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.
범용 Cursor 플러그인은 [02-03-CURSOR_PLUGINS.md](02-03-CURSOR_PLUGINS.md)를 본다.
React 개발용 Node·브라우저 확장·Cursor 플러그인은 [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md)를 본다.
Spring Boot 개발용 JDK·Gradle·Cursor 플러그인은 [04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md)를 본다.
Git·GitHub CLI·Cursor Git 플러그인은 [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md)를 본다.
Python 개발용 인터프리터·venv·Cursor 플러그인은 [07-02-PYTHON_SETUP_MAC.md](07-02-PYTHON_SETUP_MAC.md)를 본다.

## 0. 전체 순서

```text
1. 요구 사항 확인
2. Homebrew와 Git 설치
3. Python 설치와 python 명령 연결   ← Hook 실행에 필요. Mac에서 가장 자주 막히는 단계
4. Cursor 설치
5. Cursor 첫 실행 설정             ← 로그인, VS Code 설정 가져오기, Privacy Mode
6. 저장소 받기
7. 폴더 열기와 작업 공간 신뢰
8. Rule, Skill, Hook 확인
9. (선택) 개발 도구 설치           ← JDK 21, Node.js
```

## 1. 요구 사항

| 항목 | 기준 |
| --- | --- |
| 운영체제 | macOS 12 (Monterey) 이상 |
| CPU | Apple Silicon, Intel 모두 지원 |
| 계정 | Cursor 계정. [cursor.com](https://cursor.com)에서 무료로 만들 수 있다 |
| 권한 | 프로그램 설치 권한. 회사 Mac은 IT 정책을 먼저 확인한다 |
| 네트워크 | cursor.com, github.com 접속 가능. 사내망이면 프록시와 승인된 LLM 경로를 확인한다 |

> 회사 보안 정책상 외부 AI 서비스 사용, 소스 전송 범위가 정해져 있을 수 있다. 설치 전에 정책을 확인한다.

## 2. Homebrew와 Git 설치

플러그인·GitHub CLI까지 포함한 상세 절차는 [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md)를 본다. 아래는 Cursor 설치에 필요한 최소 절차다.

터미널을 연다. (`Cmd+Space` → "터미널")

### 2.1 Homebrew

```bash
brew --version
```

나오지 않으면 [brew.sh](https://brew.sh)의 설치 명령을 실행한다. 설치가 끝나면 화면에 나오는 **Next steps**의 `eval "$(...brew shellenv)"` 명령을 그대로 실행해 PATH에 등록한다.

### 2.2 Git

```bash
git --version
```

Xcode Command Line Tools 설치 창이 뜨면 **설치**를 누른다. 또는 Homebrew로 설치한다.

```bash
brew install git
```

사용자 정보를 설정한다.

```bash
git config --global user.name "홍길동"
git config --global user.email "hong@company.com"
git config --global core.autocrlf input
```

## 3. Python 설치와 `python` 명령 연결

Hook 스크립트(`.cursor/hooks/*.py`)는 `hooks.json`에 적힌 대로 **`python` 명령**으로 실행된다.
macOS는 기본으로 `python3`만 있고 `python`은 없는 경우가 많다. **`python`이 없으면 Hook이 동작하지 않는다.**
Python 앱·venv·플러그인까지 쓰려면 [07-02-PYTHON_SETUP_MAC.md](07-02-PYTHON_SETUP_MAC.md)를 본다.

### 3.1 확인

```bash
python --version
```

`Python 3.10` 이상이 나오면 다음 단계로 간다. `command not found`가 나오거나 버전이 낮으면 아래를 진행한다.

### 3.2 설치

```bash
brew install python
```

Homebrew Python은 `python3`만 바로 만들고, 버전 없는 `python`은 별도 폴더에 둔다. 그 폴더를 PATH에 추가한다.

```bash
echo 'export PATH="$(brew --prefix python)/libexec/bin:$PATH"' >> ~/.zprofile
source ~/.zprofile
python --version
```

`which python`의 결과가 `.../libexec/bin/python`이면 정상이다.

### 3.3 Cursor가 PATH를 못 읽을 때

Dock이나 Launchpad로 실행한 앱은 터미널과 PATH가 다를 수 있다.
8.3에서 Hooks 채널에 `python: command not found`가 나오면 아래 중 하나를 한다.

- Cursor를 완전히 종료(`Cmd+Q`)하고 다시 실행한다.
- 터미널에서 `cursor .`로 저장소를 열어 터미널의 PATH를 그대로 쓰게 한다. (5.4 참고)

## 4. Cursor 설치

1. [cursor.com/download](https://cursor.com/download)에 접속한다.
2. macOS용 설치 파일(`.dmg`)을 받는다. Apple Silicon과 Intel을 모두 지원한다.
3. `.dmg`를 열고 **Cursor** 아이콘을 **Applications** 폴더로 끌어 놓는다.
4. **응용 프로그램**에서 Cursor를 실행한다. "인터넷에서 다운로드한 앱" 확인 창이 나오면 **열기**를 누른다.

Homebrew를 쓴다면:

```bash
brew install --cask cursor
```

## 5. Cursor 첫 실행 설정

### 5.1 로그인

Cursor를 실행하고 안내가 나오면 Cursor 계정으로 로그인한다.

### 5.2 VS Code 설정 가져오기 (VS Code를 쓰던 경우)

1. `Cmd+Shift+J`로 Cursor Settings를 연다.
2. **General → Account**에서 **VS Code Import**의 **Import**를 누른다.

확장, 테마, 설정, 단축키를 가져온다. Cursor는 Open VSX 확장 저장소를 쓰므로 일부 VS Code 확장은 없을 수 있다.

### 5.3 Privacy Mode

회사 코드를 다룬다면 켠다.

1. `Cmd+Shift+J`로 Cursor Settings를 연다.
2. **General**에서 **Privacy Mode**를 켠다.

팀 계정은 기본으로 켜져 있고, 관리자가 강제할 수 있다.

### 5.4 터미널에서 `cursor` 명령 쓰기 (권장)

Mac에서는 3.3의 PATH 문제를 피할 수 있어서 설정을 권장한다. 공식 문서가 아니라 Cursor 포럼에서 안내하는 방법이다.

1. `Cmd+Shift+P`로 명령 팔레트를 연다.
2. **Shell Command: Install 'cursor' command in PATH**를 실행한다.
3. 터미널을 새로 열고 `cursor --version`을 확인한다.

## 6. 저장소 받기

소스를 둘 위치에서 저장소를 받는다. 경로에 한글과 공백이 없는 곳을 권장한다.

```bash
mkdir -p ~/workspace
cd ~/workspace
git clone https://github.com/ByounggwanLee/Cursor.git
cd Cursor
```

## 7. 폴더 열기와 작업 공간 신뢰

1. 터미널에서 `cursor .`를 실행한다. 또는 Cursor에서 **File → Open Folder**로 저장소 폴더를 연다.
2. "이 폴더의 작성자를 신뢰합니까?" 창이 나오면 **신뢰(Trust)**를 고른다.

> **프로젝트 Hook은 신뢰한 작업 공간에서만 실행된다.** 신뢰하지 않으면 위험 명령 차단과 감사 로그가 동작하지 않는다.

**폴더는 저장소 루트(`.cursor` 폴더가 보이는 위치)로 연다.** 상위 폴더나 하위 폴더를 열면 Rule과 Hook을 찾지 못한다.
Finder에서 `.cursor`처럼 점으로 시작하는 폴더가 안 보이면 `Cmd+Shift+.`을 누른다.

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
2. 출력 패널(`Cmd+Shift+U`)의 채널 목록에서 **Hooks**를 골라 오류가 없는지 본다.

`python: command not found`가 보이면 3장과 3.3을 다시 확인한다.

### 8.4 동작 테스트

Agent 채팅에 아래처럼 요청한다. 저장소에는 `.env`가 없으므로 Hook이 동작하지 않아도 피해가 없는 명령이다.

```text
터미널에서 cat .env 를 실행해줘
```

`[shell_guard] 차단: 비밀 파일 출력` 메시지와 함께 실행이 막히면 정상이다.
`No such file or directory`가 나오면 Hook이 실행되지 않은 것이니 10장을 본다.

이어서 터미널에서 감사 로그가 생겼는지 확인한다.

```bash
tail -n 5 .cursor/hooks/logs/audit.jsonl
```

> 감사 로그는 Git에 올라가지 않는다.

## 9. (선택) 개발 도구 설치

Rule이 기준으로 삼는 개발 스택이다. 코드를 빌드하고 테스트하려면 설치한다.

| 도구 | 버전 | 설치 |
| --- | --- | --- |
| JDK | 21 | Spring Boot 전용 절차는 [04-02-SPRINGBOOT_SETUP_MAC.md](04-02-SPRINGBOOT_SETUP_MAC.md). 요약: `brew install --cask temurin@21` |
| Node.js | LTS | React 전용 절차는 [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md). 요약: `brew install node` |
| Gradle | 프로젝트 Wrapper 사용 | 별도 설치 불필요 (`./gradlew`) |

```bash
java -version
node -v
npm -v
```

`./gradlew` 실행 시 `Permission denied`가 나오면 실행 권한을 준다.

```bash
chmod +x gradlew
```

## 10. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| Customize에 Rule이 없다 | 저장소 루트가 아닌 폴더를 열었다 | `.cursor`가 보이는 폴더를 다시 연다 |
| Hook이 전혀 실행되지 않는다 | 작업 공간을 신뢰하지 않았다 | 폴더를 다시 열고 신뢰를 선택한다 |
| Hooks 채널에 `python: command not found` | `python` 명령이 없거나 Cursor가 PATH를 못 읽는다 | 3.2로 `python`을 연결하고, `Cmd+Q` 후 `cursor .`로 다시 연다 |
| `python`은 되는데 Hook 오류가 난다 | Python 3.9 이하 | `python --version`이 3.10 이상인지 확인한다 |
| `hooks.json`을 고쳤는데 반영이 안 된다 | 다시 읽지 못했다 | 저장하면 자동 반영된다. 안 되면 Cursor를 재시작한다 |
| 정상 명령이 차단된다 | `shell_guard.py` 오탐 | 우회하지 말고 패턴 수정을 PR로 올린다 |
| `git push`가 인증 오류 | GitHub 로그인 필요 | 터미널에서 직접 `git push`를 한 번 실행해 로그인한다 |

## 11. 완료 체크리스트

- [ ] `git --version`, `python --version`(3.10 이상)이 나온다
- [ ] Cursor에 로그인했고 Privacy Mode 정책을 확인했다
- [ ] 저장소 루트 폴더를 열고 신뢰했다
- [ ] Customize에 Rule 10개, Skill 5개, Hook 4개가 보인다
- [ ] `cat .env` 요청이 차단되고 감사 로그가 쌓인다
