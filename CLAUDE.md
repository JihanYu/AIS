# AIS - 자동매매 시스템

키움증권 REST API를 활용한 자동매매 시스템입니다. 텔레그램 봇을 통해 사용자와 상호작용하며 매매 전략을 실행합니다.

## 프로젝트 구조

```
AIS/
├── main.py                  # 프로그램 진입점 및 핵심 로직
├── config/
│   ├── config.py            # API 키, URL 등 설정값 로드
│   └── data/
│       ├── settings.json         # 런타임 설정 (동적 변경)
│       └── settings-default.json # 설정 기본값
├── api/                     # 키움 REST API TR별 호출 모듈
├── realtime/                # 웹소켓 실시간 데이터 수신 및 처리
├── telegram/
│   ├── tel_send.py          # 텔레그램 메시지 전송
│   └── commands/            # 사용자 명령어 처리 모듈
├── trading/                 # 매매 전략 로직
├── utils/                   # 공통 유틸리티
├── tr_docs/                 # 키움 API TR 명세 파일
└── examples/                # 사용 예시 스크립트
```

## 핵심 설정 (`config/config.py`)

- API 키·토큰은 `build/keys.txt`에서 로드 (줄 순서: 실거래 app_key, 실거래 app_secret, 모의 app_key, 모의 app_secret, 텔레그램 토큰, 텔레그램 chat_id)
- 실거래: `https://api.kiwoom.com` / `wss://api.kiwoom.com:10000`
- 모의투자: `https://mockapi.kiwoom.com` / `wss://mockapi.kiwoom.com:10000`
- 텔레그램 토큰 및 chat_id도 `build/keys.txt`에서 읽어 `config.py`의 `telegram_token`, `telegram_chat_id`로 제공

## 개발 규칙

### 보안
- `build/keys.txt`와 `config/config.py`의 실제 키·토큰 값은 절대 커밋하지 않는다.
- `.gitignore`에 `build/` 및 민감 파일이 포함되어 있는지 반드시 확인한다.

### 코드 스타일
- Python 표준 스타일(PEP 8) 준수
- 함수명은 키움 API TR 코드(`fn_au10001`, `fn_ka10032`)를 접두어로 사용
- API 호출 함수는 `api/` 디렉토리에, 전략 로직은 `trading/` 디렉토리에 위치
- 공통으로 쓰이는 헬퍼는 `utils/`에 작성

### 디렉토리 원칙
| 디렉토리 | 추가할 코드 |
|----------|------------|
| `api/` | 키움 TR 호출 함수 (TR별 파일 분리) |
| `realtime/` | 웹소켓 연결·데이터 파싱 |
| `telegram/` | 메시지 전송, 수신 파싱 |
| `telegram/commands/` | 개별 텔레그램 명령어 핸들러 |
| `trading/` | 매매 전략 클래스/함수 |
| `utils/` | 프로젝트 전반 공통 유틸 |
| `config/data/` | JSON 설정 파일만 (소스코드 없음) |
| `tr_docs/` | API 명세 문서만 (소스코드 없음) |

### TR 명세서
- TR에 필요한 명세서는 `tr_docs/` 폴더에 있다. 파일명은 `{TR 코드}.json` 형식이다 (예: `tr_docs/au10001.json`, 접근토큰 발급).
- TR 호출 코드를 작성하거나 수정하기 전에 해당 TR의 명세서를 먼저 확인한다.

### 텔레그램 메시지 전송
- `telegram/tel_send.py`의 `send_message(message: str) -> bool` 사용
- `parse_mode="HTML"` 적용 중 — HTML 태그 사용 가능

### 모의투자 vs 실거래
- 개발·테스트는 항상 모의투자(`paper_*`) 환경에서 진행
- 실거래 전환 시 `real_*` 변수로 교체하고 반드시 검토 후 실행

## 브랜치
개발 브랜치: `claude/admiring-mendel-ip6ehb`
