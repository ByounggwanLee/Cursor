"""세션 시작 시 Rule/Hook과 맞는 코딩 우선순위를 컨텍스트에 주입한다."""

import json
import sys

CONTEXT = """[session_policy] 저장소 코딩 우선순위 (00-common §4.5 / instruction)
1. 보안 최우선 — 시크릿·인가·Entity/Feign을 API에 노출하지 않음 (40-security, secret_guard)
2. 예외 — CustomException/ErrorCode → GlobalExceptionHandler → AxResponseEntity (20-springboot, 60-api)
3. 로깅 필수 — System.out/printStackTrace 금지, SLF4J (70-logging, code_policy_guard)
4. 응답 — AxResponseEntity + success/message/data/error/statusCode/statusText/timestamp/path, 목록은 PageResponse
5. DTO — *Request/*Response + MapStruct, Naming Match(65). dto.common 금지 → common.response
6. DB — BaseEntity 감사 컬럼, snake_case 복수 테이블 (50-database)
7. DevTools는 local만. 테스트 라인 커버리지 목표 80% (80-testing)
8. Hook — shell_guard/secret_guard는 deny·ask, code_policy_guard는 경고 후 같은 턴에 수정. 우회 금지
"""


def main() -> None:
    _ = sys.stdin.buffer.read()
    sys.stdout.write(
        json.dumps(
            {
                "additional_context": CONTEXT,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
