# 03-02. React 개발 환경 설치 가이드 (macOS)

목차: [Contents.md](Contents.md)

이 문서는 Mac에서 Cursor 에이전트와 함께 React(TypeScript, Vite)를 개발할 때 필요한 **프로그램**과 **플러그인(확장)** 설치 절차다.
Cursor 자체 설치가 아직이면 먼저 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)를 끝낸다. Windows는 [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md)를 본다.

프론트 코딩 규칙은 `.cursor/rules/30-react.mdc`를 따른다. 에이전트 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.
Cursor에서 앱 실행·디버깅은 [03-03-REACT_RUN_DEBUG.md](03-03-REACT_RUN_DEBUG.md)를 본다.

## 0. 전체 순서

```text
1. 이미 갖춰야 할 것 확인
2. Homebrew 확인
3. Node.js LTS 설치
4. 패키지 매니저 확인 (npm)
5. 브라우저와 개발자 도구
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

없으면 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md) 2장을 먼저 끝낸다. 아래 Node 설치는 Homebrew를 기준으로 한다.

## 3. Node.js LTS 설치

React와 Vite는 Node.js가 필요하다. **LTS**를 쓴다.

### 3.1 설치 여부 확인

```bash
node -v
npm -v
```

`node`가 `v20` 이상, `npm`이 `10` 근처면 다음 장으로 가도 된다. `v18`도 동작하지만 새로 설치할 때는 LTS를 고른다.

### 3.2 설치

```bash
brew install node
```

특정 메이저만 고정하려면:

```bash
brew install node@22
brew link --overwrite --force node@22
```

설치 후 터미널을 **새로 열고** 확인한다.

```bash
node -v
npm -v
which node
```

`which node`가 Homebrew 경로(`.../homebrew/...` 또는 `/opt/homebrew/...`)를 가리키면 정상이다.

### 3.3 (선택) 버전을 여러 개 쓸 때

팀마다 Node 버전이 다르면 `nvm`을 쓸 수 있다. 필수는 아니다.

```bash
brew install nvm
mkdir -p ~/.nvm
```

설치 후 화면에 나오는 안내에 따라 `~/.zprofile` 또는 `~/.zshrc`에 nvm 초기화 코드를 넣는다. 그다음:

```bash
source ~/.zprofile
nvm install --lts
nvm use --lts
node -v
```

Cursor를 Dock에서 실행하면 nvm PATH를 못 읽을 수 있다. 그런 경우 터미널에서 `cursor .`로 프로젝트를 연다.

## 4. 패키지 매니저

기본은 **npm**이다. Node를 설치하면 같이 온다.

```bash
npm -v
npm config get registry
```

사내 Nexus/Artifactory를 쓰면 IT에서 안내한 registry로 바꾼다. 임의로 바꾸지 않는다.

`pnpm`이나 `yarn`을 쓰려면 프로젝트에 이미 lock 파일이 있을 때만 맞춘다. 없으면 새로 추가하지 말고 에이전트에게 물어본 뒤 승인받는다 (`00-common` 의존성 기준).

```bash
# 프로젝트가 pnpm-lock.yaml을 쓸 때만
npm install -g pnpm
pnpm -v
```

## 5. 브라우저와 개발자 도구

### 5.1 브라우저

Chrome 또는 Safari 최신 버전을 쓴다. React 개발은 Chrome을 권장한다.

```bash
# Chrome이 없으면
brew install --cask google-chrome
```

### 5.2 React Developer Tools

1. Chrome: [React Developer Tools](https://chromewebstore.google.com/detail/react-developer-tools/fmkadmapgofadopljbjfkapdkoienihi)

설치 후 Vite 개발 서버 페이지를 열고 개발자 도구(`Cmd+Option+I`) → **Components** 탭이 보이면 정상이다.

Safari만 쓰는 경우 Safari의 개발자용 메뉴를 켜야 한다. React 전용 확장은 Chrome이 더 편하다.

### 5.3 (선택) Redux DevTools

프로젝트가 Redux를 쓸 때만 설치한다. 아직 상태 라이브러리를 정하지 않았다면 넣지 않는다.

## 6. Cursor 확장(플러그인) 설치

Cursor는 VS Code와 같은 확장 UI를 쓴다. 확장은 Open VSX 기준으로 제공되므로, VS Code Marketplace에만 있는 확장은 없을 수 있다.

### 6.1 설치 방법

1. `Cmd+Shift+X`로 확장 패널을 연다.
2. 아래 이름을 검색한다.
3. **Install**을 누른다.

명령 팔레트(`Cmd+Shift+P`)에서 `Extensions: Install Extensions`를 써도 된다.

### 6.2 필수에 가까운 확장

| 확장 이름(검색어) | 용도 | 왜 필요한가 |
| --- | --- | --- |
| ESLint | 저장·편집 시 lint 표시 | `30-react`의 품질 기준 |
| Prettier - Code formatter | 코드 포맷 | 포맷 논쟁을 줄인다 |

기본 TypeScript 언어 서비스는 Cursor에 포함되어 있다. 별도 TypeScript 확장이 없어도 `.tsx` 편집은 된다.

### 6.3 React 작업에 권장하는 확장

| 확장 이름(검색어) | 용도 |
| --- | --- |
| ES7+ React/Redux/React-Native snippets | `rafce` 같은 React 스니펫 |
| Auto Rename Tag | JSX 태그 이름을 같이 바꿈 |
| Path Intellisense | import 경로 자동완성 |
| Error Lens | 오류·경고를 줄 옆에 표시 |
| Pretty TypeScript Errors | TypeScript 오류 메시지 가독성 |
| Tailwind CSS IntelliSense | **Tailwind를 쓰는 프로젝트만** |

### 6.4 테스트·품질 (프로젝트가 쓸 때)

| 확장 이름(검색어) | 용도 |
| --- | --- |
| Vitest | Vitest 테스트 실행·디버그 |
| Playwright Test for VSCode | E2E를 Playwright로 쓸 때 |
| Code Spell Checker | 오타 방지 (선택) |

### 6.5 포맷터를 Prettier로 맞추기

1. `Cmd+,`로 Settings를 연다.
2. `Default Formatter`를 검색한다.
3. **Editor: Default Formatter**를 `Prettier - Code formatter`로 고른다.
4. **Editor: Format On Save**를 켠다.

워크스페이스 설정 예 (`frontend/.vscode/settings.json`이 생기면 그쪽이 우선한다):

```json
{
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit"
  },
  "typescript.tsdk": "node_modules/typescript/lib"
}
```

`typescript.tsdk`는 프로젝트에 `typescript`가 설치된 뒤에만 의미가 있다. 전역 TypeScript보다 프로젝트 버전을 쓰라는 뜻이다.

### 6.6 확장 설치를 터미널로 할 때

`cursor` 명령이 PATH에 있으면:

```bash
cursor --install-extension dbaeumer.vscode-eslint
cursor --install-extension esbenp.prettier-vscode
cursor --install-extension formulahendry.auto-rename-tag
cursor --install-extension christian-kohler.path-intellisense
cursor --install-extension usernamehw.errorlens
```

확장 ID가 Open VSX에 없으면 설치가 실패한다. 그 경우 확장 패널에서 검색해 설치한다.

## 7. 프로젝트에서 동작 확인

프론트 폴더가 아직 없으면 에이전트에게 뼈대 생성을 요청하기 전에, 로컬에서 Vite React 템플릿이 뜨는지만 확인해도 된다.

```bash
cd /tmp
npm create vite@latest react-check -- --template react-ts
cd react-check
npm install
npm run dev
```

브라우저에서 `http://localhost:5173`이 열리면 Node와 npm은 정상이다. 확인이 끝나면 폴더를 지운다.

```bash
cd ..
rm -rf react-check
```

실제 업무 프로젝트에서는:

```bash
cd ~/workspace/project/frontend
npm install
npm run lint
npm run test
npm run dev
```

프로젝트에 없는 스크립트는 실행하지 않는다. `package.json`의 `scripts`를 먼저 본다.

Apple Silicon에서 네이티브 모듈 오류가 나면:

```bash
node -p "process.arch"
# arm64 여야 한다. x64면 Rosetta 터미널을 쓰는 중일 수 있다.
```

## 8. 에이전트와 함께 쓸 때

에이전트는 `30-react.mdc`를 기준으로 화면을 만든다. 개발자는 아래만 맞추면 된다.

| 확인 | 방법 |
| --- | --- |
| Rule | Customize → Rules에 `30-react`가 있다 |
| 요청 | "frontend에 Vite React TypeScript로 시작"처럼 폴더와 스택을 말한다 |
| 검증 | 에이전트가 `npm install` / `npm run lint` / `npm test`를 돌렸는지 보고를 본다 |
| Hook | `npm install axios`처럼 **패키지 추가**는 확인 창이 뜰 수 있다. 내용을 보고 허용한다 |
| 의존성 | 새 라이브러리는 승인 전제다. 에이전트가 이유와 라이선스를 말하면 검토한다 |
| PATH | Hook·터미널이 `node`/`npm`을 못 찾으면 `cursor .`로 프로젝트를 연다 |

에이전트에게 맡기기 좋은 요청 예:

```text
frontend에 Vite + React + TypeScript 뼈대를 만들고,
ESLint와 공통 API 클라이언트 자리까지 맞춰줘.
의존성은 승인된 것만 쓰고, npm install과 lint 결과까지 보고해줘.
```

## 9. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `node`를 찾을 수 없음 | PATH 미반영 | 터미널을 다시 연다. Cursor는 `Cmd+Q` 후 `cursor .`로 연다 |
| Dock Cursor만 `npm` 실패 | GUI 앱 PATH | `cursor .`로 실행하거나 shell 초기화 파일을 점검한다 |
| `npm create`가 느리다 | 네트워크·registry | 회사 미러 설정을 확인한다 |
| ESLint가 안 뜬다 | 확장 미설치 또는 프로젝트에 ESLint 없음 | 확장 설치 후 `npm install` |
| Prettier와 ESLint가 싸운다 | 규칙 충돌 | 프로젝트의 `eslint-config-prettier` 설정을 따른다 |
| `.tsx` import에 빨간 줄 | TypeScript 서버 캐시 | 명령 팔레트 → `TypeScript: Restart TS Server` |
| 확장이 검색되지 않는다 | Open VSX에 없음 | 대체 확장을 찾거나 팀 표준 목록을 따른다 |
| `npm install`이 Hook에서 확인을 요구한다 | `shell_guard` 정책 | 패키지 이름을 확인하고 허용한다 |
| `EACCES` / 권한 오류 | 전역 npm을 sudo로 설치한 이력 | `sudo`로 npm을 쓰지 않는다. Homebrew Node를 다시 설치한다 |

## 10. 완료 체크리스트

- [ ] `node -v`(LTS), `npm -v`가 나온다
- [ ] Chrome에 React Developer Tools가 있다
- [ ] Cursor에 ESLint, Prettier가 설치됐다
- [ ] Format On Save가 Prettier로 동작한다
- [ ] `npm create vite@latest ... -- --template react-ts`로 샘플이 실행되거나, 프로젝트 `frontend`에서 `npm install`이 된다
- [ ] 에이전트에게 React 작업을 맡길 때 `30-react` 기준으로 요청할 수 있다
