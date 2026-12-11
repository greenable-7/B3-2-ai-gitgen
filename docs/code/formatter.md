# formatter.py : 형식 정리
| 함수 | 입력 → 출력 | 설명 |
|---|---|---|
| `clean_lines(text)` | 글 → 줄 목록 | 빈 줄과 코드블록 표시 제거 |
| `trim_title(line, limit)` | 첫 줄 → 제목 | `##`, `제목:` 같은 장식 제거, 길면 `...` |
| `to_bullet(line)` | 줄 → `- 줄` | `*`, `1.` 등을 `- `로 통일 |
| `format_commit(answer)` | AI 답변 → 커밋 출력 | 첫 줄은 제목, 나머지는 불릿 |
| `format_pr(answer)` | AI 답변 → PR 출력 | 섹션별로 줄을 모으고, 빈 섹션은 `(직접 작성 필요)` |
