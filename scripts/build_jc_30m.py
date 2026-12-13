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

    # 同步回填/保留五项玩法初始开盘赔率 jc_odds_init.json（只写入缺失场次，永不覆盖已有初盘）
    try:
        cur_path = ROOT / "matches.json"
        if cur_path.exists():
            cur_mj = json.loads(cur_path.read_text(encoding="utf-8"))
            init_path = ROOT / "jc_odds_init.json"
            init_doc = json.loads(init_path.read_text(encoding="utf-8")) if init_path.exists() else {}
            init_map = init_doc.get("matches") if isinstance(init_doc, dict) and isinstance(init_doc.get("matches"), dict) else {}

            # 从 git log 最早几条 matches.json 快照回填尚未记录的初盘
            hist_res = subprocess.run(
                ["git", "-C", str(ROOT), "log", "-n", "40", "--reverse", "--format=%H %ct", "--", "matches.json"],
                capture_output=True, text=True, check=False
            )
            snaps = []
            for line in (hist_res.stdout or "").splitlines():
                parts = line.strip().split()
                if len(parts) == 2 and parts[1].isdigit():
                    snaps.append((parts[0], int(parts[1])))

            active_keys = set()
            by_code = {}

            def active_collect(sd, lst):
                for m in (lst or []):
                    if m and m.get("code"):
                        active_keys.add(f"{sd}|{m['code']}")

            active_collect(cur_mj.get("salesDate", ""), cur_mj.get("matches"))
            for ud in (cur_mj.get("upcomingDays") or []):
                active_collect(ud.get("salesDate", ""), ud.get("matches"))

            def merge_init(sd, lst, at_hm):
                for m in (lst or []):
                    if not m or not m.get("code"):
                        continue
                    k = f"{sd}|{m['code']}"
                    if k not in active_keys:
                        continue
                    rec = init_map.get(k)
                    if not rec:
                        init_map[k] = {
                            "code": m["code"],
                            "at": at_hm,
                            "spf": m.get("spf"),
                            "rqspf": m.get("rqspf"),
                            "score": m.get("score") or {},
                            "tg": m.get("tg") or {},
                            "htft": m.get("htft") or {},
                        }
                    else:
                        for mk in ("spf", "rqspf"):
                            if not rec.get(mk) and m.get(mk):
                                rec[mk] = m.get(mk)
                        for mk in ("score", "tg", "htft"):
                            cur_d = m.get(mk) or {}
                            old_d = rec.get(mk) or {}
                            if isinstance(cur_d, dict) and isinstance(old_d, dict):
                                for ok, ov in cur_d.items():
                                    if ok not in old_d or old_d[ok] is None:
                                        old_d[ok] = ov
                                rec[mk] = old_d

            # 先按时间正序回填 git 历史最早出现的赔率，再用当前 matches.json 补齐新增场次
            for s_sha, s_ts in snaps:
                s_show = subprocess.run(
                    ["git", "-C", str(ROOT), "show", f"{s_sha}:matches.json"],
                    capture_output=True, text=True, encoding="utf-8", errors="replace", check=False
                )
                if s_show.returncode != 0 or not s_show.stdout:
                    continue
                try:
                    smj = json.loads(s_show.stdout)
                except Exception:
                    continue
                s_hm = datetime.fromtimestamp(s_ts, BJ).strftime("%H:%M")
                merge_init(smj.get("salesDate", ""), smj.get("matches"), s_hm)
                for ud in (smj.get("upcomingDays") or []):
                    merge_init(ud.get("salesDate", ""), ud.get("matches"), s_hm)

            cur_hm = datetime.now(BJ).strftime("%H:%M")
            merge_init(cur_mj.get("salesDate", ""), cur_mj.get("matches"), cur_hm)
            for ud in (cur_mj.get("upcomingDays") or []):
                merge_init(ud.get("salesDate", ""), ud.get("matches"), cur_hm)

            init_map = {k: v for k, v in init_map.items() if k in active_keys}
            for k, v in init_map.items():
                if v.get("code"):
                    by_code[v["code"]] = v
            init_payload = {
                "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
                "matches": init_map,
                "byCode": by_code,
            }
            init_path.write_text(json.dumps(init_payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"Wrote {init_path}: {len(init_map)} active matches")
    except Exception as e:
        print(f"init backfill warn: {e}")


if __name__ == "__main__":
    main()
