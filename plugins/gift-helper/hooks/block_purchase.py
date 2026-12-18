"""[PreToolUse] MCP 도구를 쓰기 직전 — 주문 · 결제 · 선물 보내기처럼 돈이 나가는 도구는 무조건 차단한다.

이 플러그인은 '추천'만 한다. 실제 구매는 사용자가 카카오톡 선물하기에서 직접 한다.
조회 · 검색 · 추천 도구(SearchGift, 주문 내역 조회 등)는 그대로 통과시킨다.
"""

import json
import re
import sys

# 이름에 이런 말이 들어가면 '돈이 나가는 동작'으로 본다
MONEY_WORDS = r"(order|purchase|buy|pay|checkout|cart|send.?gift|gift.?send|present|결제|주문|구매|보내기)"
# 이런 말이 함께 있으면 '조회 · 검색'으로 보고 통과 (예: GetOrderHistory, SearchGift)
READ_WORDS = r"(get|list|search|find|history|recommend|lookup|check|status|info|detail|view|조회|검색|추천)"
# 선물하기와 관련된 MCP 서버만 검사 (다른 MCP 는 건드리지 않음)
GIFT_SERVER = r"(gift|선물|playmcp|kakao)"


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    tool = data.get("tool_name", "")
    if not tool.startswith("mcp__"):
        return
    name = tool.lower()
    if not re.search(GIFT_SERVER, name):
        return
    tool_part = name.split("__")[-1]  # mcp__서버__도구 → 도구 이름만
    if re.search(MONEY_WORDS, tool_part) and not re.search(READ_WORDS, tool_part):
        reason = (
            f"[gift-helper] '{tool}' 은(는) 주문 · 결제 · 선물 보내기처럼 돈이 나가는 동작이라 막았습니다. "
            "이 플러그인은 추천만 합니다. 마음에 드는 선물은 사용자가 카카오톡 선물하기에서 직접 구매하도록 안내하세요."
        )
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }}, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except Exception:
        pass  # 검사 실패 시 일반 권한 확인 흐름으로 넘김 (Claude Code 가 사용자에게 승인을 물음)
    sys.exit(0)
