#!/usr/bin/env python3
"""
从 Git 历史自动提取约 30 分钟前的 matches.json 快照，生成独立文件 jc_odds_30m.json，
供竞猜板块与串关计算器对比胜平负、让球、比分、总进球、半全场 5 项赔率升降。
独立文件不会被外部 matches.json auto-sync 覆盖。
"""
import json
import subprocess
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BJ = timezone(timedelta(hours=8))


def main():
    now_ts = int(time.time())
    target_ts = now_ts - 30 * 60
    res = subprocess.run(
        ["git", "-C", str(ROOT), "log", "-n", "15", "--format=%H %ct", "--", "matches.json"],
        capture_output=True, text=True, check=False
    )
    commits = []
    for line in (res.stdout or "").splitlines():
        parts = line.strip().split()
        if len(parts) == 2 and parts[1].isdigit():
            commits.append((parts[0], int(parts[1])))

    if not commits:
        print("No git history for matches.json")
        return

    # 排除最新一条（< 10 分钟前），优先找最接近 30 分钟前的提交
    older = [c for c in commits if now_ts - c[1] >= 10 * 60]
    chosen = min(older, key=lambda c: abs(c[1] - target_ts)) if older else commits[-1]
    sha, cts = chosen
    show = subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{sha}:matches.json"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", check=False
    )
    if show.returncode != 0 or not show.stdout:
        print("Failed to read historical matches.json")
        return

    old_mj = json.loads(show.stdout)
    at_str = datetime.fromtimestamp(cts, BJ).strftime("%H:%M")
    out_map = {}

    def collect(lst):
        for m in (lst or []):
            if not m or not m.get("code"):
                continue
            out_map[m["code"]] = {
                "spf": m.get("spf"),
                "rqspf": m.get("rqspf"),
                "score": m.get("score"),
                "tg": m.get("tg"),
                "htft": m.get("htft"),
            }

    collect(old_mj.get("matches"))
    for ud in (old_mj.get("upcomingDays") or []):
        collect(ud.get("matches"))

    payload = {
        "at": at_str,
        "commit": sha[:7],
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "matches": out_map,
    }
    p = ROOT / "jc_odds_30m.json"
    p.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {p}: ref={at_str} ({sha[:7]}), {len(out_map)} matches, {p.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
