"""[SessionStart] Claude Code 를 새로 켰을 때 — 2주 안에 챙길 기념일이 있으면 한 줄로 알려 준다.

기념일 목록: ~/.claude/gift-helper/dates.json  (/gift-helper:dates 스킬로 추가 · 관리)
  [{"name": "엄마", "relation": "가족", "occasion": "생일", "date": "03-15", "memo": "꽃 좋아함"}]

- 새 세션(startup)일 때만 알린다. /clear · 이어하기 · 압축 때는 조용히 넘어간다.
- 챙길 기념일이 없으면 아무것도 띄우지 않는다.
- systemMessage 로 사용자에게만 보여 주고, Claude 맥락(토큰)에는 넣지 않는다.
- 어떤 오류가 나도 exit 0 → Claude 시작을 절대 막지 않는다.
"""

import json
import sys
from datetime import date
from pathlib import Path

DATES_FILE = Path.home() / ".claude" / "gift-helper" / "dates.json"
WITHIN_DAYS = 14


def days_until(mmdd, today):
    """'MM-DD' 기념일까지 남은 날 (오늘 = 0). 올해 지났으면 내년 기준. 2월 29일은 평년엔 2월 28일로."""
    month, day = (int(x) for x in mmdd.split("-"))
    for year in (today.year, today.year + 1):
        try:
            d = date(year, month, day)
        except ValueError:  # 2월 29일
            d = date(year, 2, 28)
        if d >= today:
            return (d - today).days
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    if data.get("source", "startup") != "startup":
        return
    try:
        dates = json.loads(DATES_FILE.read_text(encoding="utf-8"))
    except Exception:
        return

    today = date.today()
    upcoming = []
    for item in dates:
        try:
            left = days_until(item["date"], today)
        except Exception:
            continue
        if left is not None and left <= WITHIN_DAYS:
            upcoming.append((left, f"{item.get('name', '?')} {item.get('occasion', '기념일')}"))
    if not upcoming:
        return

    upcoming.sort()
    parts = [("오늘" if d == 0 else f"{d}일 뒤") + f" {what}" for d, what in upcoming[:3]]
    msg = "🎂 " + " · ".join(parts) + " — /gift-helper:gift 로 선물을 골라 보세요"
    print(json.dumps({"systemMessage": msg}, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows 콘솔 한글 깨짐 방지
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
