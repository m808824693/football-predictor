#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sync_news.py — 足球资讯同步（GitHub Actions 版，纯 Python 标准库，零依赖）

移植自 King 的「足球新闻资讯」空间（静态站无服务器，改为定时任务产出 news.json）：
  - ESPN 各联赛新闻接口（英超/西甲/德甲/意甲/法甲/欧冠/国家队/最新）
  - BBC Sport、Sky Sports 足球 RSS（归入「最新」，标题含转会关键词的另标「转会」）
  - ESPN「最新」里标题/摘要含转会关键词的另标「转会」
每天北京时间 09:00 / 20:00 由 .github/workflows/sync-news.yml 运行两次。
英文标题/摘要原样保留（静态站无翻译服务），点击跳原文。
某个源失败只跳过该源；全部失败则非零退出且不写文件，保留旧 news.json。
"""

import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

BJ = timezone(timedelta(hours=8))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

# ESPN 联赛接口当前不按联赛过滤（各联赛返回同一批），故只抓 all 一次，
# 按文章 categories 里的 leagueId 分类；无对应分类的只进「最新」。
ESPN_LEAGUE_IDS = {23: "英超", 15: "西甲", 10: "德甲", 12: "意甲",
                   9: "法甲", 2: "欧冠"}
ESPN_NATIONAL_IDS = {4, 76, 60, 2557}  # 世界杯/非洲杯等国家队赛事
RSS_SOURCES = [
    ("BBC Sport", "https://feeds.bbci.co.uk/sport/football/rss.xml", "最新"),
    ("Sky Sports", "https://www.skysports.com/rss/12691", "转会"),
]
TRANSFER_RE = re.compile(
    r"transfer|sign(s|ed|ing)?\b|deal|loan|bid|target|agree|medical|"
    r"转会|签约|租借|加盟", re.I)
MAX_PER_LEAGUE = 18
MAX_TOTAL = 160


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def espn_articles():
    url = ("https://site.api.espn.com/apis/site/v2/sports/soccer/"
           "all/news?limit=50")
    data = json.loads(fetch(url).decode("utf-8", "replace"))
    out = []
    for a in data.get("articles") or []:
        headline = (a.get("headline") or "").strip()
        if not headline:
            continue
        img = ""
        for im in a.get("images") or []:
            if im.get("url"):
                img = im["url"]
                break
        leagues = ["最新"]
        for c in a.get("categories") or []:
            lid = c.get("leagueId")
            if lid in ESPN_LEAGUE_IDS:
                leagues.append(ESPN_LEAGUE_IDS[lid])
            elif lid in ESPN_NATIONAL_IDS:
                leagues.append("国家队")
            if c.get("description") == "soccer transfers":
                leagues.append("转会")
        for league in dict.fromkeys(leagues):
            out.append({
            "id": f"espn-{a.get('id')}",
            "headline": headline,
            "description": (a.get("description") or "").strip(),
            "url": ((a.get("links") or {}).get("web") or {}).get("href")
                   or f"https://www.espn.com/soccer/story/_/id/{a.get('id')}",
            "image": img,
            "published": a.get("lastModified") or a.get("published") or "",
            "league": league,
            "source": "ESPN",
            })
    return out


def rss_articles(source, url, league):
    root = ET.fromstring(fetch(url))
    out = []
    for item in root.iter("item"):
        def text(tag):
            el = item.find(tag)
            return (el.text or "").strip() if el is not None and el.text else ""
        headline = text("title")
        link = text("link")
        if not headline or not link:
            continue
        published = ""
        pub = text("pubDate")
        if pub:
            try:
                published = parsedate_to_datetime(pub).astimezone(
                    timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            except Exception:
                published = ""
        image = ""
        for el in item.iter():
            if el.tag.endswith("thumbnail") or el.tag.endswith("content"):
                image = el.get("url") or image
        desc = re.sub(r"<[^>]+>", "", text("description")).strip()
        out.append({
            "id": f"{source}-{link}",
            "headline": headline,
            "description": desc,
            "url": link,
            "image": image,
            "published": published,
            "league": league,
            "source": source,
        })
    return out[:MAX_PER_LEAGUE]


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("news.json")
    articles, seen, ok_sources = [], set(), 0

    def add(items):
        for a in items:
            key = a["url"] or a["id"]
            # 同一篇文章可同时属于联赛与「最新/转会」，按 (url, league) 去重
            if (key, a["league"]) in seen:
                continue
            seen.add((key, a["league"]))
            articles.append(a)
            if a["league"] in ("最新",) and TRANSFER_RE.search(
                    a["headline"] + " " + a["description"]):
                t = dict(a, league="转会")
                if (key, "转会") not in seen:
                    seen.add((key, "转会"))
                    articles.append(t)

    try:
        add(espn_articles())
        ok_sources += 1
    except Exception as e:  # noqa: BLE001
        print(f"[warn] ESPN 抓取失败: {e}", file=sys.stderr)
    for source, url, league in RSS_SOURCES:
        try:
            add(rss_articles(source, url, league))
            ok_sources += 1
        except Exception as e:  # noqa: BLE001
            print(f"[warn] {source} RSS 抓取失败: {e}", file=sys.stderr)

    if not ok_sources or not articles:
        print("[fatal] 所有资讯源均失败，退出不写文件", file=sys.stderr)
        return 1

    articles.sort(key=lambda a: a["published"], reverse=True)
    articles = articles[:MAX_TOTAL]
    doc = {
        "updatedAt": datetime.now(BJ).strftime("%Y-%m-%d %H:%M"),
        "schedule": "每天北京时间 09:00 / 20:00 更新",
        "sources": ["ESPN", "BBC Sport", "Sky Sports"],
        "articles": articles,
    }
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1),
                    encoding="utf-8")
    by_league = {}
    for a in articles:
        by_league[a["league"]] = by_league.get(a["league"], 0) + 1
    print(f"news.json: {len(articles)} 条 {by_league}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
