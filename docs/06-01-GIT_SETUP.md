# 06-01. Git 프로그램·플러그인 설치 가이드

목차: [Contents.md](Contents.md)

이 문서는 Cursor 에이전트와 함께 Git·GitHub 작업을 할 때 필요한 **프로그램**과 **플러그인(확장)** 설치 절차다.
Git 브랜치·커밋·PR 규칙은 `.cursor/rules/90-git-delivery.mdc`를 따른다. 에이전트 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.

Cursor 자체 설치가 아직이면 OS별 문서를 먼저 끝낸다.

- Windows: [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)
- macOS: [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)

## 0. 전체 순서

```text
1. Git CLI 설치·설정          ← Windows / Mac
2. (선택) GitHub CLI
3. Cursor 확장(플러그인) 설치
4. Cursor·터미널에서 동작 확인
5. 에이전트와 함께 쓸 때 확인
6. 문제 해결
```

## 1. Git CLI 설치·설정

### 1.1 Windows

```powershell
git --version
```

없으면:

```powershell
winget install --id Git.Git -e
```

또는 [git-scm.com](https://git-scm.com/download/win)에서 설치한다. 설치 후 PowerShell을 **새로 연다**.

```powershell
git config --global user.name "홍길동"
git config --global user.email "hong@company.com"
git config --global core.autocrlf true
git config --global init.defaultBranch main
```

### 1.2 macOS

```bash
git --version
```

Xcode Command Line Tools만으로도 `git`이 나올 수 있다. Homebrew로 최신을 쓰려면:

```bash
brew install git
```

설정:

```bash
git config --global user.name "홍길동"
git config --global user.email "hong@company.com"
git config --global core.autocrlf input
git config --global init.defaultBranch main
```

### 1.3 공통 확인

```bash
git config --global --list
git status
```

회사 이메일을 쓴다. 개인 메일과 업무 저장소를 섞지 않는다.

## 2. (선택) GitHub CLI

PR 생성·리뷰·이슈를 터미널에서 할 때 쓴다. Cursor 에이전트도 `gh`를 쓸 수 있다.

### Windows

```powershell
winget install --id GitHub.cli -e
gh --version
gh auth login
```

### macOS

```bash
brew install gh
gh --version
gh auth login
```

`gh auth login`에서 GitHub.com → HTTPS(또는 SSH) → 브라우저 로그인을 고른다.

## 3. Cursor 확장(플러그인) 설치

Cursor는 VS Code와 같은 확장 UI를 쓴다. 확장은 Open VSX 기준이라 Marketplace에만 있는 확장은 없을 수 있다.
소스 제어(Source Control) 기본 기능은 Cursor에 포함되어 있다. 아래는 **추가** 플러그인이다.

### 3.1 설치 방법

1. Windows: `Ctrl+Shift+X` / macOS: `Cmd+Shift+X`
2. 이름을 검색한다.
3. **Install**을 누른다.

### 3.2 권장 확장

| 확장 이름(검색어) | 용도 | 비고 |
| --- | --- | --- |
| GitLens | blame, 파일·라인 이력, 비교 | Git 이력을 IDE 안에서 볼 때 |
| Git Graph | 브랜치·커밋 그래프 | `feature`/`hotfix` 흐름 확인 |
| Git History | 파일·라인별 커밋 이력 | 특정 파일 추적용 |
| GitHub Pull Requests | PR 목록·리뷰·체크아웃 | GitHub 연동. Open VSX에 없으면 생략 |
| GitHub Repositories | 원격 저장소 탐색 | 선택 |
| Conventional Commits | 커밋 메시지 타입 보조 | `90-git-delivery`의 `feat`/`fix` 형식과 맞출 때 |

### 3.3 있으면 좋은 확장

| 확장 이름(검색어) | 용도 |
| --- | --- |
| Gitignore | `.gitignore` 템플릿 |
| Diff | 파일 비교 UI 강화 |
| Error Lens | 충돌 마커·오류를 줄 옆에 표시 |

### 3.4 넣지 않는 것

| 종류 | 이유 |
| --- | --- |
| 자동 force push / main 직접 push 도구 | `90-git-delivery`와 Hook(`shell_guard`) 정책과 충돌한다 |
| 커밋 메시지·히스토리를 임의로 재작성하는 자동화 | 승인 없는 amend/rebase는 금지에 가깝다 |
| 시크릿을 커밋 전에 무시하는 우회 도구 | `secret_guard`와 반대로 간다 |

### 3.5 터미널로 설치할 때

`cursor` 명령이 PATH에 있으면:

```bash
cursor --install-extension eamodio.gitlens
cursor --install-extension mhutchie.git-graph
cursor --install-extension donjayamanne.githistory
```

확장 ID가 Open VSX에 없으면 설치가 실패한다. 그 경우 확장 패널에서 검색해 설치한다.

### 3.6 Cursor 설정 권장값

Settings(`Ctrl+,` / `Cmd+,`)에서 아래를 맞춘다.

| 설정 | 권장 | 이유 |
| --- | --- | --- |
| Git: Confirm Sync | 켜기 | 실수 push 방지 |
| Git: Enable Smart Commit | 끄기 | 스테이징 없이 커밋되는 실수 방지 |
| Git: Autofetch | 켜기(선택) | 원격 변경을 빨리 인지 |
| Diff Editor: Ignore Trim Whitespace | 팀 합의 | CRLF/공백 노이즈 감소 |

워크스페이스 예:

```json
{
  "git.confirmSync": true,
  "git.enableSmartCommit": false,
  "git.autofetch": true
}
```

## 4. 동작 확인

```bash
git --version
gh --version          # 설치했을 때만
git status
git branch -a
```

Cursor에서:

1. 왼쪽 **Source Control**에 변경 파일이 보인다.
2. Git Graph(설치 시)에서 브랜치가 보인다.
3. GitLens(설치 시)로 파일 상단·라인 blame이 보인다.

인증 확인(GitHub):

```bash
# HTTPS를 쓰면 첫 push/pull 때 로그인 창이 뜬다
git ls-remote origin

# gh를 쓰면
gh auth status
gh repo view
```

## 5. 에이전트와 함께 쓸 때

| 확인 | 방법 |
| --- | --- |
| Rule | Customize → Rules에 `90-git-delivery`가 있다 |
| 커밋 | 에이전트는 **요청하기 전에 커밋하지 않는다**. 커밋을 원할 때만 요청한다 |
| 푸시 | `main`/`develop` 직접 push는 Hook이 막을 수 있다. PR 흐름을 쓴다 |
| PR | `gh pr create` 또는 GitHub 웹/확장을 쓴다 |
| 비밀 | `.env`, 키 파일은 커밋하지 않는다. Hook·`.gitignore`를 확인한다 |

에이전트에게 맡기기 좋은 요청 예:

```text
변경 사항 기준으로 커밋 메시지를 90-git-delivery 형식에 맞게 제안해줘.
커밋은 내가 승인한 뒤에만 해줘.
```

```text
현재 브랜치에서 develop 대상 PR 초안을 만들어줘.
force push와 main 직접 병합은 하지 마.
```

## 6. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `git`을 찾을 수 없음 | 미설치·PATH | OS별 1장을 다시 하고 터미널·Cursor를 재시작 |
| push 인증 실패 | GitHub 로그인 없음 | `gh auth login` 또는 터미널에서 push 한 번으로 로그인 |
| GitLens가 검색되지 않음 | Open VSX에 없음 | Git Graph / Git History로 대체하거나 팀 표준 확장을 따른다 |
| CRLF 경고가 많다 | `core.autocrlf` | Windows는 `true`, macOS는 `input` |
| 에이전트 push가 차단됨 | `shell_guard` | `main` 직접 push 대신 PR을 쓴다. 필요하면 로컬에서 정책을 지킨 채 푸시한다 |
| 커밋에 시크릿 포함 경고 | Hook / 실수 스테이징 | 커밋을 취소하고 `.gitignore`에 넣은 뒤 다시 스테이징한다 |

## 7. 완료 체크리스트

- [ ] `git --version`이 나오고 `user.name` / `user.email`이 설정됐다
- [ ] (선택) `gh auth status`가 로그인 상태다
- [ ] Cursor에 GitLens 또는 Git Graph 중 하나 이상이 설치됐다
- [ ] Source Control에서 변경·diff를 볼 수 있다
- [ ] `90-git-delivery` 기준으로 브랜치·커밋·PR을 요청할 수 있다
