COMMON_RULE = "너는 Git 변경 내용을 정리하는 도우미다. 한국어로 작성하고, diff에 없는 내용은 지어내지 마라. 설명이나 코드블록 없이 결과만 출력해라."
TEMPLATES   = {
    "commit": """커밋 메시지를 작성해라.
- 첫 줄: 'feat|fix|docs|refactor|chore: 요약' 형식, 50자 이내
- 한 줄 비우고, 핵심 변경 사항을 '- ' 불릿 1~3개로 작성""",
    "pr": """Pull Request 초안을 작성해라.
- 첫 줄: PR 제목만, 80자 이내
- 이어서 아래 세 섹션을 그대로 쓰고 각 섹션에 '- ' 불릿을 1개 이상 작성
## Why
## What
## How to Test""",
}

# AI에게 보낼 messages 목록 구성
def build_messages(command, status, diff, reason):
    context = f"[변경 이유]\n{reason or '입력 없음'}\n\n[git status]\n{status}\n[git diff]\n{diff}"
    return [
        {"role": "system", "content": f"{COMMON_RULE}\n{TEMPLATES[command]}"},
        {"role": "user",   "content": context},
    ]
