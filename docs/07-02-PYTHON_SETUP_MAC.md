# 07-02. Python 개발 환경 설치 가이드 (macOS)

목차: [Contents.md](Contents.md)

이 문서는 Mac에서 Cursor 에이전트와 함께 **Python**을 개발할 때 필요한 **프로그램**과 **플러그인(확장)** 설치 절차다.
Cursor 자체 설치가 아직이면 먼저 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)를 끝낸다. Windows는 [07-01-PYTHON_SETUP_WINDOWS.md](07-01-PYTHON_SETUP_WINDOWS.md)를 본다.

이 저장소의 Hook(`.cursor/hooks/*.py`)도 Python 3.10 이상이 필요하고, **`python` 명령**으로 호출된다. Hook만 쓸 때는 설치 가이드의 Python 장으로도 충분하고, **앱·스크립트·테스트를 개발**할 때는 이 문서를 따른다.
에이전트 사용법은 [01-02-CURSOR_AGENT_GUIDE.md](01-02-CURSOR_AGENT_GUIDE.md)를 본다.

## 0. 전체 순서

```text
1. 이미 갖춰야 할 것 확인
2. Homebrew 확인
3. Python 3.12+ (또는 팀 지정) 설치
4. pip · venv 확인
5. (선택) 버전 관리 도구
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
| 이 저장소 | 루트 폴더를 Cursor로 열고 신뢰함 |

## 2. Homebrew 확인

```bash
brew --version
```

없으면 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md) 2장을 먼저 끝낸다. 아래 설치는 Homebrew를 기준으로 한다.

## 3. Python 설치

권장 버전은 **3.12** 이상이다. Hook·이 저장소 기준으로는 **3.10 이상**이면 된다. 팀에 고정 버전이 있으면 그것을 따른다.

macOS 시스템 Python은 건드리지 않는다. Homebrew 또는 pyenv로 설치한 인터프리터를 쓴다.

### 3.1 설치 여부 확인

```bash
python --version
python3 --version
which python
which python3
pip3 --version
```

`python --version`이 3.10 이상이면 Hook·개발 모두에 유리하다. `python3`만 되고 `python`이 없으면 Hook이 실패할 수 있으니 3.3을 본다.

### 3.2 설치

```bash
brew install python@3.12
```

설치 후 터미널을 **새로 열고** 확인한다.

```bash
brew --prefix python@3.12
python3.12 --version
```

`PATH`에 Homebrew Python이 앞에 오는지 확인한다. Apple Silicon은 보통 `/opt/homebrew`.

```bash
echo 'export PATH="$(brew --prefix python@3.12)/bin:$PATH"' >> ~/.zprofile
source ~/.zprofile
python3 --version
```

### 3.3 `python` 명령 연결 (Hook용)

Cursor Hook은 `python`을 호출한다. `python3`만 있으면:

```bash
# Homebrew python@3.12 기준. 경로는 brew --prefix로 확인한다
mkdir -p "$HOME/.local/bin"
ln -sf "$(brew --prefix python@3.12)/bin/python3.12" "$HOME/.local/bin/python"
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zprofile
source ~/.zprofile
python --version
```

상세는 [02-02-INSTALL_MAC.md](02-02-INSTALL_MAC.md)의 Python 장을 따른다.

Cursor를 Dock에서만 실행하면 shell PATH를 못 읽을 수 있다. 그런 경우 터미널에서 `cursor .`로 프로젝트를 연다.

## 4. pip와 가상환경 (venv)

전역에 패키지를 쌓지 않는다. 프로젝트마다 `venv`를 쓴다.

```bash
cd ~/workspace/project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

비활성화:

```bash
deactivate
```

`.venv/`는 Git에 올리지 않는다. `.gitignore`에 넣는다.

| 파일 | 설치 |
| --- | --- |
| `requirements.txt` | `pip install -r requirements.txt` |
| `requirements-dev.txt` | 개발·테스트용을 나눈 경우 추가로 설치 |
| `pyproject.toml` | 팀이 Poetry/uv/pdm을 쓸 때만. **신규 도구는 승인 후** |

```bash
pip install -r requirements.txt
```

사내 PyPI 미러가 있으면 IT 안내의 `index-url`을 쓴다. 임의로 바꾸지 않는다.

## 5. (선택) 버전·도구 관리

필수는 아니다. 팀 표준이 있을 때만 맞춘다.

| 도구 | 용도 | 설치 예 |
| --- | --- | --- |
| `pyenv` | 여러 Python 버전 | `brew install pyenv` 후 shell 초기화 |
| `uv` | 빠른 pip/venv 대체 | 승인 후 공식 설치 |
| `poetry` | 의존성·배포 | 승인 후 |

```bash
brew install pyenv
# 설치 후 화면에 나오는 대로 ~/.zprofile 에 초기화 코드를 넣는다
pyenv install 3.12.8
pyenv global 3.12.8
python --version
```

새 패키지 매니저는 `00-common` 의존성 기준에 따라 **승인 전**에 이유·라이선스를 적는다.

## 6. Cursor 확장(플러그인) 설치

Cursor는 VS Code와 같은 확장 UI를 쓴다. 확장은 Open VSX 기준이라 Marketplace에만 있는 확장은 없을 수 있다.

### 6.1 설치 방법

1. `Cmd+Shift+X`로 확장 패널을 연다.
2. 아래 이름을 검색한다.
3. **Install**을 누른다.

### 6.2 필수에 가까운 확장

| 확장 이름(검색어) | 용도 | 왜 필요한가 |
| --- | --- | --- |
| Python | 실행·디버그·인터프리터 선택 | `.py` 개발의 기본 |
| Pylance | 타입·자동완성·진단 | 편집기 언어 서비스 |
| Python Debugger | 브레이크포인트 디버그 | 디버그 구성 |

### 6.3 권장 확장

| 확장 이름(검색어) | 용도 |
| --- | --- |
| Ruff | lint·포맷 (팀이 Ruff를 쓸 때) |
| Black Formatter | 포맷 (팀이 Black을 쓸 때) |
| isort | import 정렬 (팀 기준이 있을 때) |
| autoDocstring | docstring 골격 |
| Error Lens | 오류를 줄 옆에 표시 |
| Even Better TOML | `pyproject.toml` 편집 |
| Jupyter | 노트북을 쓸 때만 |

포맷터·린터는 **프로젝트에 이미 있는 도구**에 맞춘다. 새로 도입하면 승인한다.

### 6.4 인터프리터를 venv로 고정

1. `Cmd+Shift+P` → `Python: Select Interpreter`
2. `.venv/bin/python`을 고른다
3. 상태 표시줄에 `.venv`가 보이면 정상이다

워크스페이스 설정 예 (`.vscode/settings.json`):

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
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

### 6.5 터미널로 설치할 때

```bash
cursor --install-extension ms-python.python
cursor --install-extension ms-python.vscode-pylance
cursor --install-extension ms-python.debugpy
cursor --install-extension charliermarsh.ruff
```

Open VSX에 없으면 확장 패널에서 검색해 설치한다.

## 7. 프로젝트에서 동작 확인

샘플로 확인:

```bash
cd /tmp
mkdir py-check && cd py-check
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
cat > test_sample.py <<'EOF'
def add(a, b):
    return a + b


def test_add():
    assert add(1, 2) == 3
EOF
pytest -q
```

`1 passed`면 Python·pip·pytest는 정상이다. 확인 후 `rm -rf /tmp/py-check`.

실제 프로젝트:

```bash
cd ~/workspace/project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
python main.py
```

프로젝트에 없는 명령은 실행하지 않는다. `README`·`pyproject.toml`·`Makefile`을 먼저 본다.

Hook용:

```bash
python --version
```

`python: command not found`면 3.3을 다시 적용하고 `Cmd+Q` 후 `cursor .`로 연다.

## 8. 에이전트와 함께 쓸 때

| 확인 | 방법 |
| --- | --- |
| 인터프리터 | Cursor가 `.venv`를 쓰는지 상태 표시줄에서 확인 |
| PATH | Dock Cursor만 쓰면 `python`/`venv`를 못 찾을 수 있다 → `cursor .` |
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

## 9. 문제 해결

| 증상 | 원인 | 해결 |
| --- | --- | --- |
| `python: command not found` | `python3`만 있음 | 3.3 심볼릭 링크·PATH |
| Dock Cursor만 Hook 실패 | GUI PATH | `cursor .`로 실행 |
| `pip`을 찾을 수 없음 | venv 미활성 | `source .venv/bin/activate`, `python -m pip` |
| 잘못된 인터프리터 | 시스템 Python | `Python: Select Interpreter` → `.venv` |
| `pytest` 미인식 | 패키지 미설치·venv 아님 | venv에서 `pip install pytest` |
| Apple Silicon 휠 오류 | 아키텍처 불일치 | `uname -m`이 `arm64`인지 확인. Rosetta 터미널이면 네이티브 터미널 사용 |
| 외부 관리 환경 오류 | Homebrew/PEP 668 | 반드시 venv 안에서 `pip install` |

## 10. 완료 체크리스트

- [ ] `python --version`이 3.10 이상(권장 3.12+)이다
- [ ] Hook용 `python` 명령이 된다
- [ ] `python3 -m venv .venv` 후 Activate·`pip`이 된다
- [ ] Cursor에 Python / Pylance가 설치됐고 인터프리터가 `.venv`다
- [ ] 샘플 또는 프로젝트에서 `pytest`(또는 팀 테스트 명령)가 된다
- [ ] `cursor .`로 열었을 때도 `python`·venv가 동작한다
