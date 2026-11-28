# 03-03. Cursor에서 React 실행·디버깅 매뉴얼

목차: [Contents.md](Contents.md)

이 문서는 Cursor에서 React(Vite, TypeScript) 앱을 **실행**하고 **디버깅**하는 절차다.
Node·확장 설치가 아직이면 먼저 OS별 문서를 끝낸다.

- Windows: [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md)
- macOS: [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md)

코딩 규칙은 `.cursor/rules/30-react.mdc`를 따른다. Spring Boot 실행·디버그는 [04-03-SPRINGBOOT_RUN_DEBUG.md](04-03-SPRINGBOOT_RUN_DEBUG.md)를 본다.
빌드 후 Windows/macOS 배포·실행은 [05-01-DEPLOY_SPRINGBOOT_REACT.md](05-01-DEPLOY_SPRINGBOOT_REACT.md)를 본다.

## 0. 사전 확인

| 항목 | 확인 |
| --- | --- |
| Node.js | `node -v`가 LTS(권장 20+) |
| npm | `npm -v` |
| 확장 | ESLint, Prettier (권장). 디버그는 Cursor 기본 + 브라우저 |
| 프로젝트 | `frontend/`(또는 프론트 루트)에 `package.json`, Vite 스크립트 |
| 브라우저 | Chrome 또는 Edge + React Developer Tools |

명령 팔레트는 Windows `Ctrl+Shift+P`, macOS `Cmd+Shift+P`다.
아래 경로는 프론트 폴더가 `frontend`일 때를 기준으로 한다. 프로젝트에 맞게 바꾼다.

## 1. 프로젝트 열기

1. Cursor에서 저장소 **루트** 또는 `frontend` 폴더를 연다.
2. `frontend/package.json`이 보이는지 확인한다.
3. 의존성이 없으면 프론트 폴더에서 설치한다.

```bash
cd frontend
npm install
```

4. `package.json`의 `scripts`에 `dev`, `build`, `preview`, `test`(또는 `vitest`)가 있는지 확인한다. 없는 스크립트는 실행하지 않는다.

## 2. 실행 방법

로컬 화면 확인은 **2.1**, Cursor에서 브라우저 디버그와 묶을 때는 **2.2 + 3장**, 배포 직전 확인은 **2.3**을 쓴다.

### 2.1 터미널에서 Vite 개발 서버

프론트 폴더에서:

```bash
npm run dev
```

정상이면 터미널에 비슷한 출력이 나온다.

```text
VITE v5.x.x  ready in xxx ms
➜  Local:   http://localhost:5173/
```

브라우저에서 `http://localhost:5173`을 연다. 포트는 `vite.config`에 따라 다를 수 있다.

중지: 해당 터미널에서 `Ctrl+C`.

다른 스크립트 예:

```bash
npm run lint
npm run build
npm run preview    # build 산출물을 로컬로 미리보기
```

### 2.2 Cursor 터미널 / Tasks로 실행

1. `` Ctrl+` `` / `` Cmd+` `` 로 터미널을 연다.
2. `frontend`로 이동 후 `npm run dev`.
3. 터미널에 나온 URL을 `Ctrl+클릭`(macOS는 `Cmd+클릭`)하면 브라우저가 열린다.

반복 실행용 태스크 예 (`frontend/.vscode/tasks.json` 또는 루트 `.vscode/tasks.json`):

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "frontend: dev",
      "type": "npm",
      "script": "dev",
      "path": "frontend",
      "problemMatcher": [],
      "isBackground": true,
      "presentation": {
        "reveal": "always",
        "panel": "dedicated"
      }
    }
  ]
}
```

실행: 명령 팔레트 → `Tasks: Run Task` → `frontend: dev`.

### 2.3 프로덕션 빌드 확인

```bash
npm run build
npm run preview
```

`preview` URL(보통 `http://localhost:4173`)에서 동작만 확인한다. 개발 중 디버그는 `dev`를 쓴다.

### 2.4 실행이 안 될 때 빠른 점검

| 증상 | 확인 |
| --- | --- |
| `npm run dev` 실패 | `node_modules` 삭제 후 `npm install` |
| 포트 충돌 | `5173` 사용 중 → 프로세스 종료 또는 `--port 5174` |
| 빈 화면·흰 화면 | 브라우저 콘솔 오류, `main.tsx` 진입점 |
| API만 실패 | 백엔드 기동·프록시·CORS (`vite.config`의 `server.proxy`) |

## 3. 브라우저 디버그 (`launch.json`)

Vite는 브라우저에서 돌아간다. Cursor에서 브레이크포인트를 쓰려면 **Chrome/Edge를 디버그 모드로 띄우는** 구성을 쓴다.

### 3.1 launch.json 예

저장소 루트 또는 `frontend/.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Frontend: Chrome",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:5173",
      "webRoot": "${workspaceFolder}/frontend",
      "sourceMaps": true
    },
    {
      "name": "Frontend: Edge",
      "type": "msedge",
      "request": "launch",
      "url": "http://localhost:5173",
      "webRoot": "${workspaceFolder}/frontend",
      "sourceMaps": true
    }
  ]
}
```

`frontend`만 워크스페이스 루트면 `"webRoot": "${workspaceFolder}"`로 바꾼다.
`type`이 없거나 실패하면 명령 팔레트에서 `Debug: Install Additional Debuggers`로 JavaScript Debugger 계열을 확인한다. Cursor에 내장된 경우가 많다.

### 3.2 디버그로 화면 열기

1. 터미널에서 `npm run dev`로 개발 서버를 **먼저** 띄운다.
2. 왼쪽 **Run and Debug** (Windows `Ctrl+Shift+D`, macOS `Cmd+Shift+D`).
3. `Frontend: Chrome` 또는 `Frontend: Edge`를 고른다.
4. F5(또는 ▶)를 누른다.
5. 디버그용 브라우저가 `http://localhost:5173`으로 열린다.

서버가 꺼져 있으면 페이지가 비거나 연결 오류가 난다. 항상 `dev` → F5 순서를 지킨다.

서버와 브라우저를 한번에 묶으려면 `compounds`와 백그라운드 태스크를 쓸 수 있다.

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Frontend: Chrome",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:5173",
      "webRoot": "${workspaceFolder}/frontend",
      "preLaunchTask": "frontend: dev"
    }
  ]
}
```

`preLaunchTask`를 쓰면 2.2의 태스크 `label`과 이름이 같아야 한다. 태스크가 백그라운드로 안 끝나면 F5가 멈춘 것처럼 보일 수 있다. 처음에는 **서버 수동 기동 + Chrome launch**를 권장한다.

## 4. 디버깅

### 4.1 Cursor에서 브레이크포인트

1. `.tsx` / `.ts` 줄 왼쪽 여백을 클릭해 빨간 점을 둔다.
2. 3장처럼 Chrome/Edge 디버그로 앱을 연다.
3. 해당 코드가 실행되는 동작(클릭, 라우트 이동, API 응답 후 렌더)을 한다.
4. Cursor가 멈추면 VARIABLES / WATCH / CALL STACK을 본다.

`webRoot`가 틀리면 브레이크포인트가 회색이거나 무시된다. 소스 맵·폴더 경로를 맞춘다.

### 4.2 디버그 툴바

| 버튼 | 단축키 (Windows) | 단축키 (macOS) | 의미 |
| --- | --- | --- | --- |
| Continue | F5 | F5 | 다음 브레이크포인트까지 계속 |
| Step Over | F10 | F10 | 현재 줄 실행 |
| Step Into | F11 | F11 | 함수 안으로 |
| Step Out | Shift+F11 | Shift+F11 | 함수 밖으로 |
| Restart | Ctrl+Shift+F5 | Cmd+Shift+F5 | 브라우저 디버그 재시작 |
| Stop | Shift+F5 | Shift+F5 | 디버그 종료(서버는 별도 종료) |

### 4.3 브라우저 DevTools와 함께

디버그 브라우저 또는 일반 Chrome에서 `F12` / `Cmd+Option+I`:

| 탭 | 용도 |
| --- | --- |
| Console | `console.log`, 예외, 네트워크 오류 메시지 |
| Sources | 브라우저 쪽 브레이크포인트, 소스 맵된 TSX |
| Network | API 상태 코드·요청/응답 바디 |
| Components (React DevTools) | 컴포넌트 트리, props, state hooks |

React Developer Tools 설치는 [03-01-REACT_SETUP_WINDOWS.md](03-01-REACT_SETUP_WINDOWS.md) / [03-02-REACT_SETUP_MAC.md](03-02-REACT_SETUP_MAC.md)를 본다.

Hooks 상태만 빠르게 볼 때는 Components 탭이 편하다. 로직 분기·서비스 호출을 한 줄씩 볼 때는 Cursor 브레이크포인트가 편하다.

### 4.4 로그로 디버그

임시로:

```tsx
console.log("user", user);
```

민감 정보(토큰, 개인정보)는 찍지 않는다. 원인 확인 후 로그는 제거한다.
ESLint가 `console`을 막으면 로컬에서만 쓰거나 개발용 로거 규칙을 팀 기준에 맞춘다.

### 4.5 Vitest 단위 테스트 디버그

프로젝트가 Vitest를 쓸 때.

**방법 A — 확장**

1. Vitest 확장이 있으면 테스트 옆 **Debug**를 누른다.
2. 테스트 파일과 `features/*/hooks` 구현에 브레이크포인트를 둔다.

**방법 B — launch.json**

```json
{
  "name": "Frontend: Vitest current file",
  "type": "node",
  "request": "launch",
  "runtimeExecutable": "npm",
  "runtimeArgs": ["run", "test", "--", "--run", "${relativeFile}"],
  "cwd": "${workspaceFolder}/frontend",
  "console": "integratedTerminal"
}
```

실제 스크립트 이름이 `test`가 아니라 `vitest`면 `package.json`에 맞게 바꾼다.

**방법 C — 터미널**

```bash
cd frontend
npx vitest --run src/features/user/hooks/useUser.test.ts
```

감시 모드:

```bash
npx vitest
```

## 5. 자주 쓰는 디버그 시나리오

### 5.1 화면이 비거나 컴포넌트가 안 보임

1. 브라우저 Console 빨간 오류를 먼저 본다.
2. `main.tsx` / 라우트 / 해당 `pages` 진입에 브레이크포인트.
3. props가 `undefined`인지 VARIABLES에서 확인한다.
4. React DevTools Components에서 트리가 기대와 같은지 본다.

### 5.2 버튼 클릭 후 API 실패

1. Network에서 요청 URL·메서드·상태 코드를 확인한다.
2. `features/*/services`의 API 함수와 `hooks`의 호출부에 브레이크포인트.
3. 요청 body·헤더·에러 변환(`ApiError`)을 Step Over로 따라간다.
4. 백엔드가 필요하면 [04-03-SPRINGBOOT_RUN_DEBUG.md](04-03-SPRINGBOOT_RUN_DEBUG.md)로 API도 같이 디버그한다.

프록시 예 (`vite.config.ts`):

```ts
server: {
  proxy: {
    "/api": "http://localhost:8080",
  },
}
```

프론트는 `/api/...`로 호출하고, 백엔드는 `8080`에서 떠 있어야 한다.

### 5.3 상태가 갱신되지 않음

1. 이벤트를 처리하는 핸들러에 브레이크포인트.
2. setState / 쿼리 invalidate 직후 값 확인.
3. React DevTools에서 해당 컴포넌트 hooks 값이 바뀌는지 본다.
4. 잘못된 의존성 배열(`useEffect`)이면 효과 안쪽과 의존값을 WATCH에 넣는다.

### 5.4 라우팅·권한

1. `ProtectedRoute` / 라우터 설정에 브레이크포인트.
2. 로그인 전후 같은 URL로 이동해 분기 차이를 본다.
3. 토큰은 Console·스크린샷에 남기지 않는다.

## 6. Full-stack으로 같이 띄울 때

| 순서 | 할 일 |
| --- | --- |
| 1 | 백엔드 `bootRun` 또는 디버그 기동 (보통 `8080`) |
| 2 | 프론트 `npm run dev` (보통 `5173`) |
| 3 | 필요하면 프론트 Chrome launch로 F5 |
| 4 | API 이슈면 Network → 백엔드 Controller/Service 브레이크포인트 |

포트·프록시는 프로젝트 설정을 따른다. 임의로 운영 URL을 프론트에 박지 않는다.

## 7. 에이전트와 함께 쓸 때

| 상황 | 요청 예 |
| --- | --- |
| 기동 실패 | "이 `npm run dev` 로그 기준으로 원인 찾아줘. 패키지는 승인 없이 추가하지 마." |
| 디버그 위치 | "이 버튼 클릭 후 500 날 때 hook/service 어디에 브레이크포인트 두면 좋은지 짚어줘." |
| launch.json | "Vite + Chrome용 launch.json 초안 만들어줘. webRoot는 frontend 기준." |

에이전트가 `dev` 서버를 띄웠다면 URL·포트를 보고에 남기게 하고, 사용 후 중지도 확인한다.

## 8. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| 브레이크포인트가 안 걸림 | `webRoot`/소스 맵 불일치 | `webRoot`를 `frontend`로, `dev`로 기동했는지 확인 |
| F5 후 빈 페이지 | `npm run dev` 미기동 | 서버 먼저 실행 |
| `.tsx`에 빨간 줄만 많고 실행은 됨 | TS 서버 캐시 | `TypeScript: Restart TS Server` |
| HMR이 안 됨 | 파일 감시·경로 | Cursor/터미널을 프로젝트 디스크에서 실행, OneDrive 등 특수 경로 주의 |
| CORS 오류 | 프록시·백엔드 CORS | 개발은 Vite proxy 권장, 백엔드 허용 origin 확인 |
| Vitest만 실패 | jsdom/환경 | `vitest` 설정·Testing Library 셋업 파일 확인 |

## 9. 완료 체크리스트

- [ ] `npm run dev`로 `localhost:5173`(또는 설정 포트)이 열린다
- [ ] Chrome/Edge `launch.json`으로 F5 디버그가 된다
- [ ] `.tsx` 브레이크포인트에서 멈추고 VARIABLES를 볼 수 있다
- [ ] 브라우저 Console·Network·React DevTools를 쓸 수 있다
- [ ] (선택) Vitest Debug 또는 `vitest --run`이 된다
- [ ] (선택) 백엔드와 프록시로 API 연동 디버그가 된다
