#!/usr/bin/env python3
"""
5 分钟极速赛果同步与复盘评分脚本：
结合 matches.json（results[] / beidan）与 live_now.json（status == 'finished'），
在比赛结束后 5~20 分钟内把具体比分同步写入 predictions_log.json 与 predictions_live_log.json。
"""
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def norm(s):
    s = unicodedata.normalize("NFD", str(s or ""))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9\u4e00-\u9fa5]+", "", s.lower())


def load_cn_en():
    mp = {}
    p = ROOT / "js" / "cn_dict.js"
    if p.exists():
        txt = p.read_text(encoding="utf-8")
        for m in re.finditer(r'"([^"]+)"\s*:\s*"([^"]+)"', txt):
            k, v = m.group(1), m.group(2)
            mp[norm(k)] = norm(v)
            mp[norm(v)] = norm(k)
    return mp


def score_snap(snap, hg, ag):
    probs = snap.get("probs") or []
    if len(probs) < 3:
        return None
    outcome = "H" if hg > ag else ("A" if hg < ag else "D")
    pick_idx = max(range(3), key=lambda i: float(probs[i]))
    pick = ["H", "D", "A"][pick_idx]
    hits = {"wdl": pick == outcome}

    rq = snap.get("rq")
    rq_pick = snap.get("rqPick")
    if isinstance(rq_pick, dict):
        if rq is None:
            rq = rq_pick.get("v")
        rq_pick = rq_pick.get("pick")
    if rq is not None and rq_pick:
        d = hg + float(rq) - ag
        rq_out = "H" if d > 0 else ("A" if d < 0 else "D")
        hits["rq"] = rq_pick == rq_out

    if snap.get("ou25") is not None:
        hits["ou"] = (float(snap["ou25"]) >= 50.0) == (hg + ag >= 3)
    if snap.get("btts") is not None:
        hits["btts"] = (float(snap["btts"]) >= 50.0) == (hg > 0 and ag > 0)
    tops = snap.get("topScores") or []
    if tops:
        hits["score"] = f"{hg}:{ag}" in tops[:4]
        hits["scoreTop1"] = tops[0] == f"{hg}:{ag}"
    return hits


def build_result_index():
    by_code = {}
    by_pair = {}
    cn_en = load_cn_en()

    def add_pair(h, a, hg, ag):
        nh, na = norm(h), norm(a)
        if not nh or not na:
            return
        by_pair[(nh, na)] = (hg, ag)
        eh, ea = cn_en.get(nh, nh), cn_en.get(na, na)
        by_pair[(eh, ea)] = (hg, ag)
        by_pair[(nh, ea)] = (hg, ag)
        by_pair[(eh, na)] = (hg, ag)

    mp = ROOT / "matches.json"
    if mp.exists():
        mj = json.loads(mp.read_text(encoding="utf-8"))
        for r in (mj.get("results") or []):
            sc = str(r.get("score") or "").split(":")
            if len(sc) >= 2 and sc[0].strip().isdigit() and sc[1].strip().isdigit():
                hg, ag = int(sc[0]), int(sc[1])
                if r.get("salesDate") and r.get("code"):
                    by_code[(r["salesDate"], r["code"])] = (hg, ag)
                add_pair(r.get("home"), r.get("away"), hg, ag)
        for b in (mj.get("beidan") or []):
            sc = str(b.get("score") or "").split(":")
            if len(sc) >= 2 and sc[0].strip().isdigit() and sc[1].strip().isdigit():
                add_pair(b.get("home"), b.get("away"), int(sc[0]), int(sc[1]))

    lp = ROOT / "live_now.json"
    if lp.exists():
        lj = json.loads(lp.read_text(encoding="utf-8"))
        for m in (lj.get("matches") or []):
            if m.get("status") == "finished" and m.get("hs") is not None and m.get("as") is not None:
                try:
                    add_pair(m.get("home"), m.get("away"), int(m["hs"]), int(m["as"]))
                except Exception:
                    pass
    return by_code, by_pair


def kickoff_elapsed(snap, now_utc):
    ko = str(snap.get("kickoff") or "")
    sd = str(snap.get("salesDate") or "")
    m = re.match(r"(\d{1,2})-(\d{1,2})\s+(\d{1,2}):(\d{2})", ko)
    if m and len(sd) >= 4 and sd[:4].isdigit():
        try:
            yr = int(sd[:4])
            # kickoff is CST (UTC+8)
            from datetime import timedelta
            ko_bj = datetime(yr, int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)), tzinfo=timezone(timedelta(hours=8)))
            return now_utc.timestamp() >= ko_bj.timestamp() + 95 * 60
        except Exception:
            pass
    if len(sd) == 10:
        try:
            dt = datetime.strptime(sd + " 00:00", "%Y-%m-%d %H:%M").replace(tzinfo=timezone(timedelta(hours=8)))
            return now_utc.timestamp() >= dt.timestamp()
        except Exception:
            pass
    return True


def process_log(path, by_code, by_pair):
    if not path.exists():
        return 0
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data.get("entries") or []
    updated = 0
    now_utc = datetime.now(timezone.utc)
    now_iso = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    for e in entries:
        if e.get("scored"):
            continue
        if not kickoff_elapsed(e, now_utc):
            continue
        res = by_code.get((e.get("salesDate"), e.get("code")))
        if not res:
            nh, na = norm(e.get("home")), norm(e.get("away"))
            if nh and na:
                res = by_pair.get((nh, na))
        if not res:
            continue
        hg, ag = res
        hits = score_snap(e, hg, ag)
        if hits is None:
            continue
        e["scored"] = True
        e["actualScore"] = f"{hg}:{ag}"
        e["hits"] = hits
        e["scoredAt"] = now_iso
        updated += 1
    if updated:
        data["updatedAt"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return updated


def main():
    by_code, by_pair = build_result_index()
    n1 = process_log(ROOT / "predictions_log.json", by_code, by_pair)
    n2 = process_log(ROOT / "predictions_live_log.json", by_code, by_pair)
    print(f"fast_score_predictions: scored {n1} in predictions_log.json, {n2} in predictions_live_log.json")


if __name__ == "__main__":
    main()
