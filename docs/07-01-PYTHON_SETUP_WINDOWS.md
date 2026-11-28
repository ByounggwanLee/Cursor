# 07-01. Python 개발 환경 설치 가이드 (Windows)

목차: [Contents.md](Contents.md)

이 문서는 Windows에서 Cursor 에이전트와 함께 **Python**을 개발할 때 필요한 **프로그램**과 **플러그인(확장)** 설치 절차다.
Cursor 자체 설치가 아직이면 먼저 [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)를 끝낸다. macOS는 [07-02-PYTHON_SETUP_MAC.md](07-02-PYTHON_SETUP_MAC.md)를 본다.

이 저장소의 Hook(`.cursor/hooks/*.py`)도 Python 3.10 이상이 필요하다. Hook만 쓸 때는 설치 가이드의 Python 장으로도 충분하고, **앱·스크립트·테스트를 개발**할 때는 이 문서를 따른다.
에이전트 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.

## 0. 전체 순서

```text
1. 이미 갖춰야 할 것 확인
2. Python 3.12+ (또는 팀 지정 LTS) 설치
3. pip · venv 확인
4. (선택) 버전 관리 도구
5. Cursor 확장(플러그인) 설치
6. 프로젝트에서 동작 확인
7. 에이전트와 함께 쓸 때 확인
8. 문제 해결
```

## 1. 이미 갖춰야 할 것

| 항목 | 확인 |
| --- | --- |
| Cursor | [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md) 완료 |
| Git | `git --version` |
| 이 저장소 | 루트 폴더를 Cursor로 열고 신뢰함 |

## 2. Python 설치

권장 버전은 **3.12** 이상이다. Hook·이 저장소 기준으로는 **3.10 이상**이면 된다. 팀에 고정 버전이 있으면 그것을 따른다.

### 2.1 설치 여부 확인

PowerShell을 연다.

```powershell
python --version
py -0p
where.exe python
pip --version
```

`Python 3.10` 이상이고 `where.exe python`이 Store(`WindowsApps`)만 가리키지 않으면 다음 장으로 가도 된다.

### 2.2 설치

```powershell
winget install --id Python.Python.3.12 -e
```

또는 [python.org](https://www.python.org/downloads/windows/)에서 설치 파일을 받고, 첫 화면에서 **Add python.exe to PATH**를 반드시 체크한다.

설치 후 **PowerShell을 새로 열고** 확인한다.

```powershell
python --version
pip --version
where.exe python
```

### 2.3 Microsoft Store 별칭이 가로챌 때

`python`을 치면 Store가 열리면:

1. **설정 → 앱 → 고급 앱 설정 → 앱 실행 별칭**
2. `python.exe`, `python3.exe` 별칭을 끈다
3. PowerShell을 다시 연다

### 2.4 `py` 런처

Windows에는 `py` 런처가 같이 올 수 있다.

```powershell
py -3.12 --version
py -3.12 -m pip --version
```

여러 버전이 있으면 Cursor·터미널에서 쓸 인터프리터를 프로젝트마다 고른다 (5.4).

## 3. pip와 가상환경 (venv)

전역에 패키지를 쌓지 않는다. 프로젝트마다 `venv`를 쓴다.

```powershell
cd D:\path\to\project
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

실행 정책 때문에 Activate가 막히면:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

회사 PC는 IT 정책을 먼저 확인한다.

비활성화:

```powershell
deactivate
```

`.venv/`는 Git에 올리지 않는다. `.gitignore`에 넣는다.

의존성 파일을 쓰는 방식은 프로젝트에 맞춘다.

| 파일 | 설치 |
| --- | --- |
| `requirements.txt` | `pip install -r requirements.txt` |
| `requirements-dev.txt` | 개발·테스트용을 나눈 경우 추가로 설치 |
| `pyproject.toml` | 팀이 Poetry/uv/pdm을 쓸 때만. **신규 도구는 승인 후** |

```powershell
pip install -r requirements.txt
```

사내 PyPI 미러가 있으면 IT 안내의 `index-url`을 쓴다. 임의로 바꾸지 않는다.

## 4. (선택) 버전·도구 관리

필수는 아니다. 팀 표준이 있을 때만 맞춘다.

| 도구 | 용도 | 설치 예 |
| --- | --- | --- |
| `pyenv-win` | 여러 Python 버전 | 팀 문서 따름 |
| `uv` | 빠른 pip/venv 대체 | 승인 후 `winget` 또는 공식 설치 |
| `poetry` | 의존성·배포 | 승인 후 |

새 패키지 매니저는 `00-common` 의존성 기준에 따라 **승인 전**에 이유·라이선스를 적는다.

## 5. Cursor 확장(플러그인) 설치

Cursor는 VS Code와 같은 확장 UI를 쓴다. 확장은 Open VSX 기준이라 Marketplace에만 있는 확장은 없을 수 있다.

### 5.1 설치 방법

1. `Ctrl+Shift+X`로 확장 패널을 연다.
2. 아래 이름을 검색한다.
3. **Install**을 누른다.

### 5.2 필수에 가까운 확장

| 확장 이름(검색어) | 용도 | 왜 필요한가 |
| --- | --- | --- |
| Python | 실행·디버그·인터프리터 선택 | `.py` 개발의 기본 |
| Pylance | 타입·자동완성·진단 | 편집기 언어 서비스 |
| Python Debugger | 브레이크포인트 디버그 | 디버그 구성 |

### 5.3 권장 확장

| 확장 이름(검색어) | 용도 |
| --- | --- |
| Ruff | lint·포맷 (팀이 Ruff를 쓸 때) |
| Black Formatter | 포맷 (팀이 Black을 쓸 때) |
| isort | import 정렬 (팀 기준이 있을 때) |
| autoDocstring | docstring 골격 |
| Error Lens | 오류를 줄 옆에 표시 |
| Even Better TOML | `pyproject.toml` 편집 |
| Jupyter | 노트북을 쓸 때만 |
| Even Better TOML / YAML | 설정 파일 편집 |

포맷터·린터는 **프로젝트에 이미 있는 도구**에 맞춘다. 새로 도입하면 승인한다.

### 5.4 인터프리터를 venv로 고정

1. `Ctrl+Shift+P` → `Python: Select Interpreter`
2. `.\.venv\Scripts\python.exe`를 고른다
3. 상태 표시줄에 `.venv`가 보이면 정상이다

워크스페이스 설정 예 (`.vscode/settings.json`):

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe",
  "python.terminal.activateEnvironment": true,
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.codeActionsOnSave": {
      "source.organizeImports": "explicit"
    }
  }
}
```

팀이 Ruff만 쓰면 `defaultFormatter`를 Ruff 확장 ID로 바꾼다.

### 5.5 터미널로 설치할 때

```powershell
cursor --install-extension ms-python.python
cursor --install-extension ms-python.vscode-pylance
cursor --install-extension ms-python.debugpy
cursor --install-extension charliermarsh.ruff
```

Open VSX에 없으면 확장 패널에서 검색해 설치한다.

## 6. 프로젝트에서 동작 확인

샘플로 확인:

```powershell
cd $env:TEMP
mkdir py-check
cd py-check
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pytest
@'
def add(a, b):
    return a + b


def test_add():
    assert add(1, 2) == 3
'@ | Set-Content -Encoding utf8 test_sample.py
pytest -q
```

`1 passed`면 Python·pip·pytest는 정상이다. 확인 후 폴더를 지운다.

실제 프로젝트:

```powershell
cd D:\path\to\project
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python main.py
```

프로젝트에 없는 명령은 실행하지 않는다. `README`·`pyproject.toml`·`Makefile`을 먼저 본다.

이 저장소 Hook 확인:

```powershell
python --version
python .cursor\hooks\shell_guard.py
```

(표준입력 JSON이 필요하면 Hook 테스트는 [02-01-INSTALL_WINDOWS.md](02-01-INSTALL_WINDOWS.md)의 Hook 확인 절차를 따른다.)

## 7. 에이전트와 함께 쓸 때

| 확인 | 방법 |
| --- | --- |
| 인터프리터 | Cursor가 `.venv`를 쓰는지 상태 표시줄에서 확인 |
| 요청 | "Python 3.12, venv, pytest로 …"처럼 버전·테스트 도구를 말한다 |
| 의존성 | `pip install` 새 패키지는 승인 전제 (`00-common`) |
| Hook | 위험 명령·시크릿 접근은 Hook이 막을 수 있다. 확인 창을 보고 허용한다 |
| 시크릿 | `.env`는 커밋하지 않는다 |

에이전트에게 맡기기 좋은 요청 예:

```text
Python 3.12 기준으로 venv와 requirements.txt를 두고,
pytest로 단위 테스트까지 돌려 결과를 보고해줘.
새 패키지는 승인 받기 전에 추가하지 마.
```

## 8. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `python`이 Store를 연다 | 앱 실행 별칭 | 2.3 |
| `pip`을 찾을 수 없음 | PATH·venv 미활성 | `python -m pip` 사용, venv Activate |
| Activate 스크립트 차단 | ExecutionPolicy | CurrentUser `RemoteSigned` (IT 확인) |
| 잘못된 인터프리터 | 전역 Python 선택됨 | `Python: Select Interpreter` → `.venv` |
| `pytest` 미인식 | 패키지 미설치·venv 아님 | venv에서 `pip install pytest` |
| Pylance 경고만 많고 실행은 됨 | 타입 stub·경로 | 인터프리터·`extraPaths` 확인 |
| Hook이 안 돌아감 | 3.9 이하 또는 `python` 없음 | 3.10+ 설치 후 Cursor 재시작 |

## 9. 완료 체크리스트

- [ ] `python --version`이 3.10 이상(권장 3.12+)이다
- [ ] Store 별칭이 `python`을 가로채지 않는다
- [ ] `python -m venv .venv` 후 Activate·`pip`이 된다
- [ ] Cursor에 Python / Pylance가 설치됐고 인터프리터가 `.venv`다
- [ ] 샘플 또는 프로젝트에서 `pytest`(또는 팀 테스트 명령)가 된다
- [ ] Hook용 `python`이 Cursor에서도 동작한다
