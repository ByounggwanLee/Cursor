"""instruction.md / Rule 금지 패턴을 편집 후 검사한다.

afterFileEdit: 위반을 audit에 남긴다.
postToolUse(Write 계열): 위반을 additional_context로 에이전트에 돌려 수정을 유도한다.
완전한 정적 분석이 아니므로 보조 통제다. CI와 코드 리뷰가 최종 게이트다.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePath

LOG_DIR = Path(__file__).resolve().parent / "logs"
LOG_FILE = LOG_DIR / "audit.jsonl"

# (id, 설명, 적용 확장자, 정규식, 플래그)
VIOLATION_RULES: list[tuple[str, str, frozenset[str], str, int]] = [
    (
        "system_out",
        "System.out/err 사용 금지 — SLF4J 로깅을 쓴다 (70-logging, instruction 금지)",
        frozenset({".java"}),
        r"\bSystem\.(out|err)\s*\.",
        0,
    ),
    (
        "print_stack_trace",
        "printStackTrace 금지 — 예외는 로거로 남긴다",
        frozenset({".java"}),
        r"\bprintStackTrace\s*\(",
        0,
    ),
    (
        "dto_common",
        "dto.common 패키지 금지 — common.response(AxResponseEntity/PageResponse)를 쓴다",
        frozenset({".java"}),
        r"\bimport\s+[\w.]+\.dto\.common\b",
        0,
    ),
    (
        "field_injection",
        "필드 @Autowired 주입 금지 — 생성자 주입(@RequiredArgsConstructor)을 쓴다 (20-springboot)",
        frozenset({".java"}),
        r"@Autowired\s*(?:\n\s*)?(private|protected|public)\s+",
        re.MULTILINE,
    ),
    (
        "devtools_prod",
        "운영/스테이징 설정에 DevTools 활성화 금지 — local 전용 (20-springboot)",
        frozenset({".yml", ".yaml", ".properties"}),
        r"devtools\s*:|spring-boot-devtools",
        re.IGNORECASE,
    ),
]

CONTROLLER_ENTITY_IMPORT = re.compile(
    r"\bimport\s+([\w.]+)\.entity\.(\w+)\s*;",
    re.IGNORECASE,
)
CONTROLLER_CLIENT_IMPORT = re.compile(
    r"\bimport\s+[\w.]+\.client\.",
    re.IGNORECASE,
)
CONTROLLER_RETURN_ENTITY = re.compile(
    r"(?:public|protected)\s+(?:[\w.]+\s+)*([A-Z]\w*(?:<[^>]+>)?)\s+\w+\s*\(",
)


def read_input() -> dict:
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    return json.loads(raw) if raw.strip() else {}


def write_output(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False))
    sys.stdout.flush()


def normalize_path(file_path: str) -> str:
    return file_path.replace("\\", "/")


def is_restricted_profile_config(file_path: str) -> bool:
    """prod/staging 설정만 DevTools 검사 대상. local의 optional 의존성 선언은 허용."""
    name = PurePath(normalize_path(file_path)).name.lower()
    return bool(
        re.search(r"application-(prod|staging)\.(yml|yaml|properties)$", name)
        or re.search(r"(^|/)(prod|staging)\.(yml|yaml|properties)$", normalize_path(file_path).lower())
    )


def is_controller(file_path: str) -> bool:
    path = normalize_path(file_path).lower()
    name = PurePath(path).name
    return name.endswith("controller.java") or "/controller/" in path


def scan_content(file_path: str, content: str) -> list[str]:
    if not content:
        return []
    suffix = PurePath(normalize_path(file_path)).suffix.lower()
    findings: list[str] = []

    for rule_id, message, suffixes, pattern, flags in VIOLATION_RULES:
        if suffix not in suffixes:
            continue
        if rule_id == "devtools_prod" and not is_restricted_profile_config(file_path):
            continue
        if re.search(pattern, content, flags):
            findings.append(f"[{rule_id}] {message}")

    if suffix == ".java" and is_controller(file_path):
        if CONTROLLER_CLIENT_IMPORT.search(content):
            findings.append(
                "[controller_feign] Controller에서 Feign/client DTO·Client import 금지 — "
                "Service 계층에서 처리한다 (20-springboot)."
            )
        entity_types = {m.group(2) for m in CONTROLLER_ENTITY_IMPORT.finditer(content)}
        if entity_types:
            findings.append(
                "[controller_entity] Controller가 entity 패키지를 import했다. "
                "Entity를 API에 노출하지 말고 Service·DTO·AxResponseEntity를 쓴다 (20-springboot)."
            )
            for match in CONTROLLER_RETURN_ENTITY.finditer(content):
                ret = match.group(1).split("<", 1)[0]
                if ret in entity_types:
                    findings.append(
                        "[controller_entity] Controller에서 Entity 반환 금지 — "
                        "AxResponseEntity<*Response>를 반환한다 (60-api)."
                    )
                    break

    return findings


def resolve_file_content(file_path: str, data: dict) -> str:
    if data.get("content"):
        return str(data["content"])
    # 디스크에 있으면 전체 파일을 우선 검사 (편집 조각만 보면 오탐·미탐이 난다)
    path = Path(file_path) if file_path else None
    if path and path.is_file():
        try:
            return path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            pass
    edits = data.get("edits") or []
    chunks = []
    for edit in edits:
        if isinstance(edit, dict) and edit.get("new_string"):
            chunks.append(str(edit["new_string"]))
    return "\n".join(chunks)


def append_audit(record: dict) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    ignore_file = LOG_DIR / ".gitignore"
    if not ignore_file.exists():
        ignore_file.write_text("*\n", encoding="utf-8")
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(json.dumps(record, ensure_ascii=False) + "\n")


def format_agent_context(file_path: str, findings: list[str]) -> str:
    lines = [
        "[code_policy_guard] instruction/Rule 위반 가능 패턴이 감지됐다. 수정하라.",
        f"file: {PurePath(file_path).name}",
    ]
    lines.extend(f"- {item}" for item in findings)
    return "\n".join(lines)


def main() -> None:
    data = read_input()
    event = data.get("hook_event_name", "")
    file_path = data.get("file_path") or ""

    # postToolUse: tool_input JSON에서 path 추출
    if not file_path and event == "postToolUse":
        tool_input = data.get("tool_input") or data.get("input") or {}
        if isinstance(tool_input, str):
            try:
                tool_input = json.loads(tool_input)
            except json.JSONDecodeError:
                tool_input = {}
        if isinstance(tool_input, dict):
            file_path = (
                tool_input.get("path")
                or tool_input.get("file_path")
                or tool_input.get("filePath")
                or ""
            )

    content = resolve_file_content(file_path, data) if file_path else ""
    findings = scan_content(file_path, content) if file_path else []

    if findings:
        append_audit(
            {
                "time": datetime.now(timezone.utc).isoformat(),
                "event": event or "code_policy",
                "file_path": file_path,
                "violations": findings,
                "conversation_id": data.get("conversation_id"),
            }
        )

    if event == "postToolUse" and findings:
        write_output({"additional_context": format_agent_context(file_path, findings)})
        return

    if event == "afterFileEdit" and findings:
        # afterFileEdit는 출력 스키마가 제한적이라 audit + agent_message 시도
        write_output(
            {
                "agent_message": format_agent_context(file_path, findings),
            }
        )
        return

    write_output({})


if __name__ == "__main__":
    main()
