"""Agent가 비밀정보 파일을 읽지 못하게 막는다.

.env.example처럼 값이 없는 예시 파일은 허용한다.
"""

import json
import re
import sys
from pathlib import PurePath

ALLOWED_NAMES = {".env.example", ".env.sample", ".env.template"}

SECRET_NAME_PATTERNS = [
    r"^\.env(\..+)?$",
    r"^id_(rsa|dsa|ecdsa|ed25519)$",
    r"^application-prod\.(yml|yaml|properties)$",
    r"^application-staging\.(yml|yaml|properties)$",
    r"^(credentials|secrets?)\.(json|ya?ml|properties|txt)$",
    r"^\.(npmrc|pypirc|netrc)$",
]

SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".jks", ".keystore", ".crt"}


def read_input() -> dict:
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    return json.loads(raw) if raw.strip() else {}


def write_output(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload))
    sys.stdout.flush()


def is_secret(file_path: str) -> bool:
    name = PurePath(file_path.replace("\\", "/")).name.lower()
    if name in ALLOWED_NAMES:
        return False
    if PurePath(name).suffix in SECRET_SUFFIXES:
        return True
    return any(re.match(pattern, name) for pattern in SECRET_NAME_PATTERNS)


def main() -> None:
    file_path = read_input().get("file_path", "")

    if file_path and is_secret(file_path):
        write_output({
            "permission": "deny",
            "user_message": f"[secret_guard] 비밀정보 파일 읽기를 차단했습니다: {PurePath(file_path).name}",
            "agent_message": "비밀정보 파일은 읽을 수 없다. 필요한 키 이름만 사용자에게 물어보라.",
        })
        return

    write_output({"permission": "allow"})


if __name__ == "__main__":
    main()
