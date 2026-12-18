# 🎁 gift-helper — 기념일 선물 비서

"엄마 생일 5만원" 한 줄이면 **카카오톡 선물하기(PlayMCP)** 에서 후보를 찾고, 선물 큐레이터 Agent 가 **3개를 골라 이유와 축하 메시지**까지 만들어 주는 Claude Code 플러그인입니다.
Skill · Hook · Agent · MCP 를 한 플러그인에 묶었고, **추천만 하고 주문 · 결제는 절대 하지 않도록** 훅으로 막아 두었습니다.

## 설치

### GitHub 에서

```
/plugin marketplace add KOO-SEUNGHOE/gift-helper-marketplace
/plugin install gift-helper@gift-helper-marketplace
```

### 로컬 폴더에서

```
/plugin marketplace add C:\경로\gift-helper-marketplace
/plugin install gift-helper@gift-helper-marketplace
```

설치 후 Claude Code 를 다시 시작하세요.

### 준비: PlayMCP 연결 (MCP)

1. [PlayMCP](https://playmcp.kakao.com) 도구함에 **카카오톡 선물하기** 추가 (카톡 전송을 쓰려면 **카카오톡 나와의 채팅방**, 캘린더 가져오기는 **톡캘린더**도)
2. claude.ai 설정 → 커넥터에서 **PlayMCP** 연결
3. Claude Code 에서 `/mcp` 로 PlayMCP 도구가 보이는지 확인

> 이 플러그인은 MCP 를 따로 넣지 않고, claude.ai 에 연결된 PlayMCP 를 그대로 씁니다. (키 · 토큰 없음)

## 구성 · 동작

| 종류 | 이름 | 하는 일 |
|---|---|---|
| Skill | `/gift-helper:gift` | 받는 사람 · 기념일 · 예산 확인 → 선물하기에서 후보 10~15개 검색 → 큐레이터에게 넘김 → 추천 3개 + 축하 메시지 2종. "카톡으로 보내 줘" 하면 나와의 채팅방으로 전송 |
| Skill | `/gift-helper:dates` | 기념일 등록 · 목록(D-day) · 삭제, 톡캘린더에서 생일 · 기념일 가져오기 |
| Agent | `@agent-gift-helper:gift-curator` | 후보 목록 안에서만 예산 · 관계 · 취향 · 리뷰 기준으로 3개 선택 (Read 만 사용) |
| Hook | SessionStart | Claude Code 를 켤 때 2주 안의 기념일을 알림 → `🎂 5일 뒤 엄마 생일 — /gift-helper:gift 로 선물을 골라 보세요` |
| Hook | PreToolUse (`mcp__.*`) | 선물하기 MCP 도구 중 주문 · 결제 · 선물 보내기 도구는 **자동 차단**, 검색 · 조회 · 추천 도구는 통과 |
| MCP | PlayMCP (카카오) | 카카오톡 선물하기 · 나와의 채팅방 · 톡캘린더 |

### 사용 예

```
/gift-helper:dates 추가 엄마 생일 3월 15일 꽃 좋아함
/gift-helper:dates 목록
/gift-helper:gift 엄마 생일 5만원
/gift-helper:gift 대학 친구 생일 2만원 커피 좋아함
```

기념일은 `~/.claude/gift-helper/dates.json` 에 저장됩니다.

## 한계

- 주문 · 결제 차단은 **도구 이름**으로 판단합니다. (Order · Purchase · Buy · Pay · Checkout · SendGift 등이 들어가고 Get · Search · History 같은 조회 단어가 없으면 차단) 이름이 전혀 다른 결제 도구는 Claude Code 의 기본 권한 확인으로 넘어갑니다.
- 상품 · 가격 · 재고는 PlayMCP 결과에 의존하며, 실제 구매 전 선물하기 앱에서 꼭 확인하세요.
- 음력 생일은 매년 양력 날짜를 직접 바꿔 주어야 합니다.
- 훅은 `python` 명령으로 실행됩니다. (Python 3 필요)

## 구조

```
gift-helper-marketplace/
├── .claude-plugin/marketplace.json
└── plugins/gift-helper/
    ├── .claude-plugin/plugin.json
    ├── skills/
    │   ├── gift/SKILL.md
    │   └── dates/SKILL.md
    ├── agents/gift-curator.md
    └── hooks/
        ├── hooks.json
        ├── upcoming_dates.py
        └── block_purchase.py
```

## 라이선스

MIT
