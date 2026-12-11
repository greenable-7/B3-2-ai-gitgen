# main.py : 전체 흐름
| 함수 | 입력 → 출력 | 설명 |
|---|---|---|
| `handle_errors(func)` | 함수 → 감싼 함수 | `func()` 실행 중 난 오류를 종류별로 받아 `sys.exit`로 메시지 출력 후 종료(코드 1). 좁은 오류(HTTPError)를 넓은 오류(URLError, OSError)보다 먼저 써야 합니다. |
| `parse_args()` | 터미널 입력 → `args` | `commit`/`pr`과 옵션을 해석. `--max-tokens`는 코드에서 `args.max_tokens`가 됩니다. |
| `main()` | 없음 → 화면 출력 | 수집 → 변경 없으면 종료 → safe-mode → 프롬프트 → 호출 → 정리 → 출력 |
