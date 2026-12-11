import argparse
import json
import subprocess
import sys
import urllib.error
from functools import wraps
from ai_client import DEFAULT_MODEL, call_ai
from formatter import format_commit, format_pr
from git_collector import collect_changes, apply_safe_mode
from prompt        import build_messages

# 모든 오류를 한곳에서 받아 원인을 출력하고 종료
def handle_errors(func):
    @wraps(func)
    def wrapper():
        try:
            func()
        except urllib.error.HTTPError as e:
            sys.exit(f"[ERROR] API 요청 실패 (HTTP {e.code}): {e.read().decode(errors='replace')[:300]}")
        except urllib.error.URLError as e:
            sys.exit(f"[ERROR] 네트워크 오류: {e.reason}")
        except TimeoutError:
            sys.exit("[ERROR] 네트워크 오류: 응답 시간이 초과되었습니다.")
        except subprocess.CalledProcessError as e:
            sys.exit(f"[ERROR] Git 명령 실패: {e.stderr.strip()}")
        except (json.JSONDecodeError, KeyError, IndexError, TypeError) as e:
            sys.exit(f"[ERROR] API 응답 형식이 예상과 다릅니다. AI_BASE_URL을 확인하세요: {e!r}")
        except (RuntimeError, ValueError, OSError) as e:
            sys.exit(f"[ERROR] {e}")
        except KeyboardInterrupt:
            sys.exit("\n[INFO] 사용자가 중단했습니다.")
    return wrapper

# CLI 명령과 옵션 정의
def parse_args():
    parser = argparse.ArgumentParser(description="AI 커밋/PR 초안 생성기")
    parser.add_argument("command",       choices=["commit", "pr"])
    parser.add_argument("--model",       default=DEFAULT_MODEL)
    parser.add_argument("--temperature", type=float, default=0.3)
    parser.add_argument("--max-tokens",  type=int,   default=600)
    parser.add_argument("--reason",      default="",  help="변경 이유")
    parser.add_argument("--safe-mode",   action="store_true", help="민감정보 마스킹 + diff 200줄 제한")
    return parser.parse_args()

# 수집 → 프롬프트 → API 호출 → 검증 → 출력
@handle_errors
def main():
    args                 = parse_args()
    status, diff, files  = collect_changes()
    if not files:
        print("[INFO] 변경 사항이 없습니다. 생성하지 않고 종료합니다.")
        return
    print(f"[INFO] Git status 수집 완료: {files}개 파일 변경 감지")
    print(f"[INFO] Git diff 수집 완료: {len(diff.splitlines())}줄")
    if args.safe_mode:
        diff = apply_safe_mode(diff)
        print(f"[INFO] safe-mode 적용: 전송할 diff {len(diff.splitlines())}줄")
    print(f"[INFO] AI API 요청 중... (model={args.model}, temperature={args.temperature}, max_tokens={args.max_tokens})")
    messages = build_messages(args.command, status, diff, args.reason)
    answer   = call_ai(messages, args.model, args.temperature, args.max_tokens)
    print("[INFO] AI API 호출 횟수: 1회")
    result   = format_commit(answer) if args.command == "commit" else format_pr(answer)
    print(f"[DONE] 초안 생성 완료 (검토 후 사용하세요)\n\n{result}")

if __name__ == "__main__":
    main()
