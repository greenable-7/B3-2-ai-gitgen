import re

COMMIT_TITLE_MAX = 72
PR_TITLE_MAX     = 80
PR_SECTIONS      = ["Why", "What", "How to Test"]
LINE             = "-" * 40

# 코드블록 표시와 빈 줄을 제거
def clean_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip() and not line.strip().startswith("```")]

# 제목 장식을 지우고 최대 길이로 자름
def trim_title(line, limit):
    title = re.sub(r"^(#+\s*)?((PR )?(Title|제목)\s*:\s*)?", "", line, flags=re.I).strip("*` ")
    return title if len(title) <= limit else title[:limit - 3] + "..."

# 어떤 줄이든 '- ' 불릿 형태로 통일
def to_bullet(line):
    return "- " + re.sub(r"^([-*•]|\d+\.)\s+", "", line)

# 커밋 제목 길이와 본문 불릿 형식을 맞춤
def format_commit(answer):
    lines = clean_lines(answer)
    title = trim_title(lines[0], COMMIT_TITLE_MAX)
    body  = "\n".join(to_bullet(line) for line in lines[1:])
    return f"--- Commit Message ---\n{title}\n\n{body}\n{LINE}"

# PR 제목 길이를 맞추고 세 섹션과 불릿을 보장
def format_pr(answer):
    lines    = clean_lines(answer)
    sections = {name.lower(): [] for name in PR_SECTIONS}
    current  = None
    for line in lines[1:]:
        key = re.sub(r"\(.*?\)", "", line).strip("#*: ").lower()
        if key in sections:
            current = key
        elif current and not line.startswith("#"):
            sections[current].append(to_bullet(line))
    body = "\n\n".join(f"## {name}\n" + "\n".join(sections[name.lower()] or ["- (직접 작성 필요)"]) for name in PR_SECTIONS)
    return f"--- PR Title ---\n{trim_title(lines[0], PR_TITLE_MAX)}\n\n--- PR Body ---\n{body}\n{LINE}"
