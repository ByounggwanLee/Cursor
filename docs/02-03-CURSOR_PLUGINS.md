# 02-03. Cursor 유용한 플러그인 설치 매뉴얼

목차: [Contents.md](Contents.md)

이 문서는 Cursor를 쓸 때 개발자에게 도움이 되는 **범용 플러그인(확장)** 설치·설정 안내다.
OS별 Cursor 설치가 아직이면 먼저 끝낸다.

- Windows: [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)
- macOS: [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)

스택 전용 확장은 이 문서에서 요약만 하고, 상세는 각 가이드를 본다.

| 스택 | 문서 |
| --- | --- |
| React / ESLint / Prettier | [03-01](03-01-REACT_SETUP_WINDOWS.md) / [03-02](03-02-REACT_SETUP_MAC.md) |
| Java / Spring Boot | [04-01](04-01-SPRINGBOOT_SETUP_WINDOWS.md) / [04-02](04-02-SPRINGBOOT_SETUP_MAC.md) |
| Git | [06-01-GIT_SETUP.md](06-01-GIT_SETUP.md) |
| Python | [07-01](07-01-PYTHON_SETUP_WINDOWS.md) / [07-02](07-02-PYTHON_SETUP_MAC.md) |
| Markdown | [01-03-MARKDOWN_GUIDE.md](01-03-MARKDOWN_GUIDE.md) |

에이전트 사용법: [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)

## 0. 전체 순서

```text
1. 확장 설치 방법과 Open VSX 주의
2. 먼저 넣을 필수·준필수 확장
3. 편집 생산성 확장
4. 문서·다이어그램 확장
5. Git / 언어 스택 확장 (링크)
6. 넣지 않는 확장
7. 추천 설정
8. 일괄 설치 명령
9. 문제 해결 · 체크리스트
```

## 1. 설치 방법

### 1.1 UI로 설치

| 동작 | Windows | macOS |
| --- | --- | --- |
| 확장 패널 | `Ctrl+Shift+X` | `Cmd+Shift+X` |
| 명령 팔레트 | `Ctrl+Shift+P` → `Extensions: Install Extensions` | `Cmd+Shift+P` |

1. 아래 **검색어**로 찾는다.
2. **Install**을 누른다.
3. 안내가 있으면 Cursor를 재로드한다.

### 1.2 터미널로 설치

`cursor` 명령이 PATH에 있을 때:

```bash
cursor --install-extension <publisher.extension-id>
```

Windows에서 `cursor`가 없으면 Cursor 설치 후 명령 팔레트 → `Shell Command: Install 'cursor' command in PATH`를 실행한다.

### 1.3 Open VSX 주의

Cursor 확장은 **Open VSX** 기준이다. VS Code Marketplace에만 있는 확장은 검색·설치가 안 될 수 있다.
실패하면 비슷한 이름의 Open VSX 확장을 쓰거나, 해당 기능을 스택 가이드의 대안으로 대체한다.

### 1.4 확장 vs Cursor 기본 기능

| 이미 Cursor에 있는 것 | 추가로 넣는 이유 |
| --- | --- |
| Source Control (Git 기본) | GitLens 등으로 이력·blame을 깊게 볼 때 |
| 검색·멀티커서·터미널 | 확장으로 UX를 보강할 때 |
| AI 채팅·에이전트 | 플러그인으로 대체하지 않는다. Rule/Skill/Hook을 쓴다 |

## 2. 먼저 넣을 확장 (준필수)

언어와 무관하게 이 저장소·일상 개발에 바로 도움이 된다.

| 우선 | 검색어 | 용도 |
| --- | --- | --- |
| 1 | Error Lens | 오류·경고를 줄 옆에 표시. 리뷰·수정 속도↑ |
| 2 | EditorConfig for VS Code | `.editorconfig`로 들여쓰기·개행을 OS/에디터 간에 맞춤 |
| 3 | markdownlint | `docs/`·README 품질. [01-03](01-03-MARKDOWN_GUIDE.md)과 맞음 |
| 4 | Markdown All in One | 목차·목록·미리보기 단축키 |
| 5 | GitLens 또는 Git Graph | 이력·브랜치. 상세는 [06-01](06-01-GIT_SETUP.md) |

EditorConfig 예 (저장소 루트 `.editorconfig`, 팀이 정하기 전 참고):

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2

[*.java]
indent_size = 4

[*.md]
trim_trailing_whitespace = false
```

Windows만 쓸 때 `end_of_line = crlf`로 팀 합의할 수 있다. Git `core.autocrlf`와 맞춰야 한다.

## 3. 편집 생산성

| 검색어 | 용도 | 비고 |
| --- | --- | --- |
| Path Intellisense | import·경로 자동완성 | 프론트·백엔드 공통 |
| Auto Rename Tag | HTML/JSX/XML 태그 이름 동시 변경 | React·MyBatis XML |
| TODO Highlight 또는 Todo Tree | `TODO`/`FIXME` 탐색 | 이슈화할 주석 추적 |
| Bookmarks | 파일 안 위치 북마크 | 큰 클래스·가이드 탐색 |
| indent-rainbow | 들여쓰기 단계 색 구분 | 선택. 눈에 거슬리면 제거 |
| Code Spell Checker | 식별자·주석 오타 | 한글 프로젝트는 영어 식별자 위주로 유용 |
| Pretty TypeScript Errors | TS 오류 메시지 가독성 | TS/React 쓸 때 |
| IntelliCode 또는 유사 AI 보조 | **넣지 않아도 됨** | Cursor 에이전트와 역할이 겹침 |

## 4. 문서·다이어그램·설정 파일

| 검색어 | 용도 |
| --- | --- |
| Markdown All in One | Markdown 편집 |
| markdownlint | Markdown lint |
| Mermaid | Mermaid 미리보기 ([01-03](01-03-MARKDOWN_GUIDE.md)) |
| YAML | `application.yml`, CI YAML |
| Even Better TOML | `pyproject.toml` 등 |
| XML | MyBatis mapper |
| DotENV | `.env` 구문 강조. **값을 커밋하지 말 것** |

## 5. 스택별 확장 (요약 + 링크)

아래는 **이름만** 적는다. 설치·설정·버전은 스택 문서를 따른다.

### 5.1 React / TypeScript

ESLint, Prettier, ES7+ React snippets, Auto Rename Tag, Path Intellisense, Vitest(프로젝트 사용 시)

→ [03-01 Windows](03-01-REACT_SETUP_WINDOWS.md) / [03-02 macOS](03-02-REACT_SETUP_MAC.md)

### 5.2 Spring Boot / Java

Extension Pack for Java, Gradle for Java, Spring Boot Extension Pack, Lombok(프로젝트 사용 시)

→ [04-01 Windows](04-01-SPRINGBOOT_SETUP_WINDOWS.md) / [04-02 macOS](04-02-SPRINGBOOT_SETUP_MAC.md)

### 5.3 Git

GitLens, Git Graph, Git History, Conventional Commits

→ [06-01](06-01-GIT_SETUP.md)

### 5.4 Python

Python, Pylance, Python Debugger, Ruff 또는 Black(팀 기준)

→ [07-01 Windows](07-01-PYTHON_SETUP_WINDOWS.md) / [07-02 macOS](07-02-PYTHON_SETUP_MAC.md)

## 6. 넣지 않는·주의할 확장

| 종류 | 이유 |
| --- | --- |
| force push / `main` 직접 push 자동화 | `90-git-delivery`, `shell_guard`와 충돌 |
| 시크릿을 무시·우회하는 도구 | `secret_guard`와 반대 |
| 중복 AI 코딩 확장 다수 | Cursor 에이전트와 겹치고 키·컨텍스트가 헷갈림 |
| 팀 미승인 포맷터를 전역 강제 | `00-common` 의존성·도구 승인 기준 |
| 미리보기만 다르고 유지비 큰 테마 팩 과다 | 필요 시 하나만 |

## 7. 추천 편집기 설정

Settings(`Ctrl+,` / `Cmd+,`) 또는 `.vscode/settings.json`:

```json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit"
  },
  "files.trimTrailingWhitespace": true,
  "files.insertFinalNewline": true,
  "errorLens.enabled": true,
  "git.confirmSync": true,
  "git.enableSmartCommit": false
}
```

- 포맷터 기본값은 **프로젝트 언어**에 맞춘다(Prettier / Black / Ruff / Java 포맷).
- 시크릿·개인 설정은 워크스페이스에 넣지 않는다.

## 8. 일괄 설치 예시

범용 세트(검색·Open VSX에 있을 때):

```bash
cursor --install-extension usernamehw.errorlens
cursor --install-extension editorconfig.editorconfig
cursor --install-extension davidanson.vscode-markdownlint
cursor --install-extension yzhang.markdown-all-in-one
cursor --install-extension eamodio.gitlens
cursor --install-extension mhutchie.git-graph
cursor --install-extension christian-kohler.path-intellisense
cursor --install-extension formulahendry.auto-rename-tag
cursor --install-extension streetsidesoftware.code-spell-checker
cursor --install-extension redhat.vscode-yaml
```

일부 ID가 없으면 해당 줄만 실패한다. 확장 패널에서 이름으로 설치한다.

언어 스택은 해당 가이드의 `cursor --install-extension ...` 절을 이어서 실행한다.

## 9. 확장 관리 팁

| 팁 | 설명 |
| --- | --- |
| 워크스페이스 추천 | `.vscode/extensions.json`의 `recommendations`에 팀 공통 확장을 적으면 Clone 후 안내가 뜬다 |
| 비활성 | 안 쓰는 확장은 Disable. 제거보다 충돌 원인 찾기가 쉽다 |
| 프로파일 | 프론트/백엔드만 쓰는 PC면 확장 프로필을 나눌 수 있다(지원 시) |
| 업데이트 | 확장 자동 업데이트는 켜 두되, 포맷이 갑자기 바뀌면 팀 채널에 알린다 |

`extensions.json` 예:

```json
{
  "recommendations": [
    "usernamehw.errorlens",
    "editorconfig.editorconfig",
    "davidanson.vscode-markdownlint",
    "eamodio.gitlens"
  ]
}
```

신규 확장을 **팀 표준으로 고정**하려면 `00-common` 의존성·도구 기준처럼 이유를 적고 합의한다.

## 10. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 확장이 검색되지 않음 | Open VSX에 없음 | 대체 확장 또는 스택 가이드 대안 |
| 설치 후 동작 없음 | 재로드 필요 | 명령 팔레트 → `Developer: Reload Window` |
| 포맷이 싸움 | 확장 여러 개가 동시 포맷 | 언어별 defaultFormatter 하나만 |
| Error Lens가 너무 시끄러움 | 경고 수준 | Error Lens 설정에서 warning 숨김 |
| GitLens 유료 안내 | 기능 일부 제한 | 무료 범위만 쓰거나 Git Graph로 대체 |
| 에이전트와 단축키 충돌 | 확장 키바인딩 | Keyboard Shortcuts에서 충돌 제거 |

## 11. 완료 체크리스트

- [ ] Cursor 설치·로그인·저장소 Trust 완료
- [ ] Error Lens, EditorConfig, Markdown 계열 중 필요한 것을 설치했다
- [ ] Git 확장([06-01](06-01-GIT_SETUP.md))을 설치했거나 기본 Source Control로 충분한지 정했다
- [ ] 담당 스택(React/Java/Python) 가이드의 확장을 설치했다
- [ ] Format on Save·defaultFormatter가 프로젝트와 맞다
- [ ] force push·시크릿 우회 확장은 넣지 않았다

## 12. 최소 추천 세트 (한눈에)

```text
공통:     Error Lens, EditorConfig, Markdown All in One, markdownlint
Git:      GitLens 또는 Git Graph
React:    ESLint, Prettier (+ 03 가이드)
Java:     Extension Pack for Java, Spring Boot Extension Pack (+ 04 가이드)
Python:   Python, Pylance (+ 07 가이드)
문서:     YAML, Mermaid(선택)
```
