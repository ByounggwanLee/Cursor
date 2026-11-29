"""Agent가 실행하려는 셸 명령을 검사해 차단(deny)하거나 사용자 확인(ask)을 요청한다.

완전한 셸 파서가 아니므로 우회될 수 있다. 운영 DB, 배포, 외부 시스템은
계정 권한과 승인 절차로 통제하고, 이 스크립트는 보조 수단으로만 쓴다.
"""

import json
import re
import sys

DENY_RULES = [
    (r"\brm\s+-[a-z]*r[a-z]*\s+(/|~|\*|[a-z]:[\\/]?)(\s|$)", "루트, 홈, 드라이브 전체 삭제"),
    (r"\bremove-item\b.*-recurse.*\s([a-z]:[\\/]?|/|~)(\s|$)", "드라이브 전체 재귀 삭제"),
    (r"\b(format\s+[a-z]:|diskpart|mkfs|dd\s+if=)", "디스크 포맷"),
    (r"\b(shutdown|restart-computer|stop-computer)\b", "시스템 종료"),
    (r"\bgit\s+push\b.*(--force|\s-f\b|--force-with-lease)", "강제 푸시"),
    (r"\bgit\s+push\b.*\b(main|master|develop)\b", "보호 브랜치 직접 푸시"),
    (r"\bdrop\s+(database|schema|table)\b", "DB 객체 삭제"),
    (r"\btruncate\s+table\b", "테이블 데이터 전체 삭제"),
    (r"\bdelete\s+from\s+[\w.\"`]+\s*(;|$|\")", "조건 없는 DELETE"),
    (r"\bkubectl\s+(apply|delete|rollout|scale|edit|patch)\b", "운영 클러스터 변경"),
    (r"\bhelm\s+(install|upgrade|uninstall|rollback)\b", "배포 변경"),
    (r"\bterraform\s+(apply|destroy|import)\b", "인프라 변경"),
    (r"\bdocker\s+push\b", "이미지 배포"),
    (r"(curl|wget)\b.*\|\s*(sh|bash|zsh|python)", "내려받은 스크립트 즉시 실행"),
    (r"(invoke-webrequest|iwr|irm|invoke-restmethod)\b.*\|\s*(iex|invoke-expression)", "내려받은 스크립트 즉시 실행"),
    (r"\b(cat|type|more|less|head|tail|get-content|gc)\b[^|]*\.env(?!\.example|\.sample)\b", "비밀 파일 출력"),
    (r"\b(cat|type|get-content|gc)\b[^|]*\.(pem|key|p12|pfx|jks)\b", "키, 인증서 출력"),
]

ASK_RULES = [
    (r"\bgit\s+push\b", "원격 저장소 푸시"),
    (r"\bgit\s+commit\b", "커밋"),
    (r"\bgit\s+(reset\s+--hard|clean\s+-[a-z]*f)", "작업 내용 폐기"),
    (r"\bnpm\s+(install|i|add)\s+(?!-)[^\s]", "npm 의존성 추가"),
    (r"\b(npm\s+(install|i)\s+-g|yarn\s+add|pnpm\s+add)\b", "패키지 추가"),
    (r"\b(printenv|get-childitem\s+env:|gci\s+env:|dir\s+env:)", "환경 변수 전체 출력"),
    (r"\bgradlew?\b.*\b(publish|bootBuildImage)\b", "배포 산출물 게시"),
    (r"\bdocker(\s+-compose|\s+compose)\s+(up|down)\b", "Docker Compose 기동/중지"),
    (r"\bdocker-compose\s+(up|down)\b", "Docker Compose 기동/중지"),
]


def read_input() -> dict:
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    return json.loads(raw) if raw.strip() else {}


def write_output(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload))
    sys.stdout.flush()


def find_match(command: str, rules: list) -> str | None:
    for pattern, reason in rules:
        if re.search(pattern, command, re.IGNORECASE):
            return reason
    return None


def main() -> None:
    command = read_input().get("command", "")

    reason = find_match(command, DENY_RULES)
    if reason:
        write_output({
            "permission": "deny",
            "user_message": f"[shell_guard] 차단: {reason}. 승인 절차를 거쳐 직접 실행하세요.",
            "agent_message": f"shell_guard가 '{reason}' 명령을 차단했다. 우회하지 말고 사용자에게 승인을 요청하라.",
        })
        return

    reason = find_match(command, ASK_RULES)
    if reason:
        write_output({
            "permission": "ask",
            "user_message": f"[shell_guard] 확인 필요: {reason}.",
            "agent_message": f"shell_guard가 '{reason}' 명령에 사용자 확인을 요청했다.",
        })
        return

    write_output({"permission": "allow"})


if __name__ == "__main__":
    main()
