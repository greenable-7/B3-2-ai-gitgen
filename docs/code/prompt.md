# prompt.py : 프롬프트
| 이름 | 입력 → 출력 | 설명 |
|---|---|---|
| `COMMON_RULE` | - | 두 명령에 공통인 규칙 |
| `TEMPLATES` | - | `commit`, `pr`별 출력 양식 |
| `build_messages(command, status, diff, reason)` | 자료 → messages 목록 | system에는 규칙, user에는 변경 이유·status·diff |
