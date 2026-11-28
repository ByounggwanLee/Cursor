"""Agent가 실행한 셸 명령과 수정한 파일을 JSON Lines로 남긴다.

명령 출력과 파일 내용은 남기지 않는다. 명령에 섞인 비밀번호와 토큰은 가린다.
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_FILE = LOG_DIR / "audit.jsonl"
MAX_COMMAND_LENGTH = 1000

MASK_PATTERNS = [
    (r"(?i)(password|passwd|pwd|secret|token|api[_-]?key)(\s*[=:]\s*|\s+)\S+", r"\1\2****"),
    (r"(?i)(authorization:\s*bearer\s+)\S+", r"\1****"),
    (r"(\s-p)\S+", r"\1****"),
]


def read_input() -> dict:
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    return json.loads(raw) if raw.strip() else {}


def mask(text: str) -> str:
    for pattern, replacement in MASK_PATTERNS:
        text = re.sub(pattern, replacement, text)
    return text[:MAX_COMMAND_LENGTH]


def build_record(data: dict) -> dict:
    event = data.get("hook_event_name", "")
    record = {
        "time": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "conversation_id": data.get("conversation_id"),
        "user": data.get("user_email"),
    }
    if event == "afterShellExecution":
        record["command"] = mask(data.get("command", ""))
        record["cwd"] = data.get("cwd")
    elif event == "afterFileEdit":
        record["file_path"] = data.get("file_path")
        record["edit_count"] = len(data.get("edits") or [])
    return record


def ensure_log_dir() -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    ignore_file = LOG_DIR / ".gitignore"
    if not ignore_file.exists():
        ignore_file.write_text("*\n", encoding="utf-8")


def main() -> None:
    record = build_record(read_input())
    ensure_log_dir()
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(json.dumps(record, ensure_ascii=False) + "\n")
    sys.stdout.write("{}")


if __name__ == "__main__":
    main()
