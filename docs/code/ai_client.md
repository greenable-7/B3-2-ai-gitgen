# ai_client.py : API 호출
| 함수 | 입력 → 출력 | 설명 |
|---|---|---|
| `read_env(name)` | 변수 이름 → 값 | 비어 있으면 `RuntimeError` |
| `call_ai(messages, model, temperature, max_tokens)` | 설정 → 답변 글 | Anthropic 규격 `/v1/messages`에 POST. system 메시지는 분리해서 전달. 60초 안에 응답이 없으면 실패. `stop_reason`이 `max_tokens`면 잘림 경고 |
