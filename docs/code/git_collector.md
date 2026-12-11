# git_collector.py : Git 수집
| 함수 | 입력 → 출력 | 설명 |
|---|---|---|
| `run_git(*args)` | git 인자 → 출력 문자열 | `check=True`라 git이 실패하면 오류 발생. `core.quotepath=false`는 한글 파일명이 깨지지 않게 합니다. |
| `collect_changes()` | 없음 → status, diff, 파일 수 | `.git`이 없으면 중단. status 첫 줄은 브랜치 정보라 파일 수에서 1을 뺍니다. 새 폴더는 한 줄로 셀 수 있습니다. |
| `apply_safe_mode(diff)` | diff → 가린 diff | `MASK_RULES`로 치환한 뒤 앞 200줄만 남깁니다. |
