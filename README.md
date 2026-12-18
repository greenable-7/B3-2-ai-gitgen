# ai-gitgen : AI 커밋/PR 초안 생성기
`git status`, `git diff` 결과를 AI에게 보내 커밋 메시지와 PR 초안을 터미널에 출력합니다. (코드생성 AI의 도움을 받아 작성)

## 1. 폴더 구조
```
ai-gitgen/
├── main.py           # CLI 옵션, 실행 흐름, 오류 처리
├── git_collector.py  # git 수집, safe-mode
├── prompt.py         # 프롬프트 구성
├── ai_client.py      # AI API 호출
├── formatter.py      # 길이/형식 규칙, 출력 구획
├── .gitignore
├── README.md
└── docs/             # 학습·평가 문서, docs/code는 파일별 설명
```

## 2. 설치
- Python 3.10 이상, Git
- 외부 라이브러리 없음 (`pip install` 불필요)

## 3. 환경변수 설정
`AI_BASE_URL`은 코디세이 API 콘솔 **문서 탭**의 주소, `AI_API_KEY`는 **Anthropic** 방식으로 발급한 키입니다.

Git Bash / macOS / Linux
```bash
export AI_BASE_URL="문서 탭의 주소"
read -s AI_API_KEY && export AI_API_KEY   # 키를 붙여넣고 Enter (화면에 안 보임)
```
Windows PowerShell
```powershell
$env:AI_BASE_URL="문서 탭의 주소"
$env:AI_API_KEY="발급받은 키"
```


## 3-1. .env 파일로 설정하기 (권장)
설정을 파일 한 곳에 모아 둡니다. 키나 주소를 바꿀 때 코드를 고치지 않고 이 파일만 고치면 됩니다.

```bash
cp .env.example .env
```
`.env`를 열어 `AI_API_KEY=` 뒤에 키를 붙여넣고 저장합니다. (`=` 양옆에 띄어쓰기와 따옴표를 넣지 않습니다.)
```bash
set -a; source .env; set +a
```
- `.env`는 `.gitignore`에 있어 GitHub에 올라가지 않습니다. 올라가는 것은 키가 빈 `.env.example`뿐입니다.
- 터미널을 새로 열면 `source` 명령을 다시 실행합니다.
- 공용 PC에서는 키가 파일에 남지 않도록 `.env` 대신 위 3장의 `read -s` 방식을 사용합니다.

## 4. 실행

**변경이 있는 Git 프로젝트의 루트**에서 실행합니다. 새 파일은 `git add` 해야 내용이 diff에 포함됩니다.
```bash
python3 /경로/ai-gitgen/main.py commit
python3 /경로/ai-gitgen/main.py pr --reason "나눗셈 오류를 막기 위해"
python3 /경로/ai-gitgen/main.py commit --safe-mode
```

| 옵션 | 기본값 | 설명 |
|---|---|---|
| `--model` | claude-haiku-4 | 사용할 모델 |
| `--temperature` | 0.3 | 낮을수록 일정, 높을수록 다양 |
| `--max-tokens` | 600 | 답변 최대 길이(토큰) |
| `--reason` | 없음 | 변경 이유 (PR의 Why에 반영) |
| `--safe-mode` | 꺼짐 | 민감정보 마스킹 + diff 200줄 제한 |

## 5. 출력 예시
아래는 형식 예시입니다. 실제 문구는 실행할 때마다 다를 수 있습니다.
```
--- Commit Message ---
feat: 나눗셈 함수 추가

- calc.py에 divide 함수 추가
- 0으로 나누는 경우 None 반환
----------------------------------------
```
```
--- PR Title ---
feat: 나눗셈 함수 추가

--- PR Body ---
## Why
- 0으로 나눌 때 프로그램이 멈추는 것을 막기 위해

## What
- calc.py에 divide 함수 추가

## How to Test
- divide(1, 0)을 실행해 None이 나오는지 확인
----------------------------------------
```

## 6. 형식 규칙 (후처리 방식)
- 커밋 제목 최대 72자(프롬프트에서는 50자 권장), PR 제목 최대 80자. 넘으면 잘라서 `...` 표시
- PR 본문은 Why / What / How to Test 필수. 빈 섹션은 `- (직접 작성 필요)`
- 재생성하지 않으므로 실행 1회당 API 호출 1회

## 7. 주의사항
- diff에는 키, 이메일 등이 섞일 수 있으니 `--safe-mode`를 권장합니다. 마스킹은 정해진 패턴만 가리므로 완전하지 않습니다.
- 코디세이에 보낸 프롬프트와 응답은 콘텐츠 이력으로 저장되어 기관 운영자가 볼 수 있습니다.
- 호출은 월 토큰 한도에서 차감됩니다.
- 결과는 초안입니다. 검토한 뒤 사용하세요. 이 도구는 commit, push, PR 생성을 하지 않습니다.

## 8. 시연 방법 (커밋 메시지 생성)
시연용 한 줄을 README에 잠깐 추가해 변경을 만들고, 끝나면 `git restore`로 원래대로 되돌립니다.

### Windows 노트북 (WSL)
```bash
cd ~/ai-gitgen
set -a; source .env; set +a
echo "시연용 한 줄" >> README.md
python3 main.py commit
git restore README.md
```
- `.env`가 없으면 3-1장대로 먼저 만듭니다.

### 교육장 Mac (공용 PC)
키가 파일과 명령 기록에 남지 않도록 `.env`를 만들지 않고 `read -s`로 입력합니다.
```bash
git clone https://github.com/greenable-7/B3-2-ai-gitgen.git
cd B3-2-ai-gitgen
unset HISTFILE
export AI_BASE_URL=https://copa.codyssey.kr
read -s AI_API_KEY
export AI_API_KEY
echo ${#AI_API_KEY}
echo "시연용 한 줄" >> README.md
python3 main.py commit
git restore README.md
```
- `read -s` 다음에는 화면에 아무것도 보이지 않습니다. 그 상태에서 키 전체를 붙여넣고 Enter를 누릅니다.
- `echo ${#AI_API_KEY}`는 키 내용 없이 글자 수만 보여줍니다. 50자 이상이면 정상입니다. 키 목록 화면의 가려진 키(`sk-cody-live-xxxx`)를 복사하면 글자 수가 짧게 나옵니다.
- 교육장 Mac의 Python 3.9.6에서도 동작을 확인했습니다.
- 시연이 끝나면 터미널을 닫습니다. 키도 함께 사라집니다.

### 정상 출력 예시
```
[INFO] Git status 수집 완료: 1개 파일 변경 감지
[INFO] Git diff 수집 완료: 9줄
[INFO] AI API 요청 중... (model=claude-haiku-4, temperature=0.3, max_tokens=600)
[INFO] AI API 호출 횟수: 1회
[DONE] 초안 생성 완료 (검토 후 사용하세요)

--- Commit Message ---
docs: README에 시연용 한 줄 추가

- README.md 끝에 시연용 텍스트 한 줄 추가
```
