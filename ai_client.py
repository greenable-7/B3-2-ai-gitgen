import json
import os
import urllib.request

DEFAULT_MODEL = "claude-haiku-4"

# 환경변수를 읽고 없으면 오류 발생
def read_env(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"{name} 환경변수가 설정되지 않았습니다.")
    return value

# Anthropic 규격 REST API를 1회 호출해 답변 텍스트를 반환
def call_ai(messages, model, temperature, max_tokens):
    api_key       = read_env("AI_API_KEY")
    base_url      = read_env("AI_BASE_URL").rstrip("/").removesuffix("/v1")
    system, *chat = messages
    body          = {"model": model, "system": system["content"], "messages": chat, "temperature": temperature, "max_tokens": max_tokens}
    headers       = {"x-api-key": api_key, "anthropic-version": "2023-06-01", "Content-Type": "application/json", "User-Agent": "ai-gitgen"}
    request       = urllib.request.Request(f"{base_url}/v1/messages", json.dumps(body).encode(), headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)
    if data.get("stop_reason") == "max_tokens":
        print("[WARN] max_tokens 한도에 도달해 답변이 잘렸습니다.")
    answer = "".join(block.get("text", "") for block in data["content"]).strip()
    if not answer:
        raise RuntimeError("AI 답변이 비어 있습니다. --max-tokens 값을 늘려 보세요.")
    return answer