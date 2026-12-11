import os
import re
import subprocess

MAX_DIFF_LINES = 200
MASK_RULES     = [
    (r"sk-[A-Za-z0-9_\-]{8,}",                                           "[MASKED_KEY]"),
    (r"[\w.+\-]+@[\w\-]+\.[\w.\-]+",                                     "[MASKED_EMAIL]"),
    (r"(?i)((?:api[_\-]?key|secret|token|password)[\"']?\s*[:=]\s*)\S+", r"\1[MASKED]"),
]

# git 명령을 실행해 결과 문자열을 반환
def run_git(*args):
    command = ["git", "-c", "core.quotepath=false", *args]
    return subprocess.run(command, capture_output=True, encoding="utf-8", errors="replace", check=True).stdout

# git status와 git diff를 수집
def collect_changes():
    if not os.path.exists(".git"):
        raise RuntimeError("Git 프로젝트 루트 디렉토리에서 실행하세요.")
    status = run_git("status", "--short", "--branch")
    diff   = run_git("diff", "--cached") + run_git("diff")
    files  = len(status.splitlines()) - 1
    return status, diff, files

# 민감정보를 가리고 diff 길이를 제한
def apply_safe_mode(diff):
    for pattern, replacement in MASK_RULES:
        diff = re.sub(pattern, replacement, diff)
    return "\n".join(diff.splitlines()[:MAX_DIFF_LINES])
