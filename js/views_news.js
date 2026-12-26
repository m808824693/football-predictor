"use strict";
/* 资讯模块自包含 DOM 与 HTML 转义助手，避免懒加载时序影响 app_core 顶层 const */
const $el = id => document.getElementById(String(id).replace(/^#/, "")); /* 调用处传 "#newsList"，getElementById 需去掉 #，否则恒为 null、资讯永远转圈 */
const escHtml = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
/* ---------- 资讯模块：移植自「足球新闻资讯」空间 ----------
   主路径：同源 news.json（GitHub Actions 每天北京时间 09:00 / 20:00 抓
   ESPN + BBC Sport + Sky Sports 生成，含英超/西甲/德甲/意甲/法甲/欧冠/
   转会/国家队/最新分类）；news.json 读不到时直连 ESPN 兜底。
   英文标题/摘要原样显示，点击跳原文（静态站无翻译服务）。 */
let NEWS_ALL = [];
let NEWS_READY = false;
let NEWS_LOADED_AT = 0;
let NEWS_FILTER = "all";
let NEWS_UPDATED = "";

function newsTime(iso) {
  const d = new Date(iso);
  if (isNaN(d.getTime())) return "";
  const diff = Date.now() - d.getTime();
  if (diff >= 0 && diff < 3600e3) return Math.max(1, Math.round(diff / 60e3)) + " 分钟前";
  if (diff >= 0 && diff < 86400e3) return Math.round(diff / 3600e3) + " 小时前";
  const p = d.toLocaleDateString("en-CA", { timeZone: "Asia/Shanghai" }).split("-");
  return Number(p[1]) + "-" + Number(p[2]) + " " + d.toLocaleTimeString("zh-CN", { hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "Asia/Shanghai" });
}

function newsCardHtml(a) {
  const t = newsTime(a.published);
  return `<a class="newscard" href="${escHtml(a.url)}" target="_blank" rel="noopener noreferrer">
    ${a.image ? `<span class="news-img"><img src="${escHtml(a.image)}" alt="" loading="lazy" onerror="this.parentElement.style.display='none'"></span>` : ""}
    <span class="news-body">
      <span class="news-top">${a.league ? `<span class="news-lg">${escHtml(a.league)}</span>` : ""}<span class="news-t">${escHtml(t)}</span></span>
      <span class="news-h">${escHtml(a.headline || "")}</span>
      ${a.description ? `<span class="news-d">${escHtml(a.description)}</span>` : ""}
      <span class="news-meta">${escHtml(a.source || "ESPN")}</span>
    </span>
  </a>`;
}

function renderNews() {
  try {
    const box = $el("#newsList");
    if (!box) return;
    const list = NEWS_FILTER === "all" ? NEWS_ALL.filter(a => a.league === "最新") : NEWS_ALL.filter(a => a.league === NEWS_FILTER);
    if (!list.length) {
      box.innerHTML = `<div class="empty">${NEWS_READY ? "暂无相关资讯" : "加载足球资讯…"}</div>`;
      return;
    }
    const src = NEWS_UPDATED
      ? `来源：ESPN · BBC Sport · Sky Sports · 更新于 ${escHtml(NEWS_UPDATED)}（每天 09:00 / 20:00）`
      : "来源：ESPN 全球足球新闻 · 实时兜底";
    box.innerHTML = `<div class="news-src">${src}</div>` + list.map(newsCardHtml).join("");
  } catch (e) {
    const b = $el("#newsList");
    if (b) b.innerHTML = '<div class="empty">资讯渲染异常：' + escHtml(e && e.message ? e.message : String(e)) + '</div>';
  }
}

function setNewsFilter(f, btn) {
  NEWS_FILTER = f;
  if (btn) {
    const wrap = $el("#newsFilter");
    if (wrap) wrap.querySelectorAll(".chip").forEach(c => c.classList.toggle("on", c === btn));
  }
  renderNews();
}

async function loadNews() {
  const box = $el("#newsList");
  try {
    if (NEWS_READY && Date.now() - NEWS_LOADED_AT < 10 * 60 * 1000) { renderNews(); return; }
    if (box) box.innerHTML = '<div class="spin">加载足球资讯…</div>';
    /* 主路径：news.json（同源，无跨域问题） */
    try {
      const r = await fetchT("./news.json?t=" + Math.floor(Date.now() / 600000), {}, 9000);
      if (r.ok) {
        const j = await r.json();
        if (j && Array.isArray(j.articles) && j.articles.length) {
          NEWS_ALL = j.articles;
          NEWS_UPDATED = j.updatedAt || "";
          NEWS_READY = true; NEWS_LOADED_AT = Date.now();
          renderNews();
          return;
        }
      }
    } catch (e) { /* 落到 ESPN 直连兜底 */ }
    const r = await fetchT("https://site.api.espn.com/apis/site/v2/sports/soccer/all/news?limit=50", {}, 9000);
    if (!r.ok) throw new Error("HTTP " + r.status);
    const j = await r.json();
    const leagueIds = { 23: "英超", 15: "西甲", 10: "德甲", 12: "意甲", 9: "法甲", 2: "欧冠" };
    const nationalIds = { 4: 1, 76: 1, 60: 1, 2557: 1 };
    const merged = [];
    (j.articles || []).forEach(a => {
      const leagues = ["最新"];
      (a.categories || []).forEach(c => {
        if (leagueIds[c.leagueId]) leagues.push(leagueIds[c.leagueId]);
        else if (nationalIds[c.leagueId]) leagues.push("国家队");
        if (c.description === "soccer transfers") leagues.push("转会");
      });
      [...new Set(leagues)].forEach(lg => merged.push({
        headline: a.headline || "",
        description: a.description || "",
        url: (a.links && a.links.web && a.links.web.href) || ("https://www.espn.com/soccer/story/_/id/" + a.id),
        image: (a.images && a.images[0] && a.images[0].url) || "",
        published: a.lastModified || a.published || "",
        league: lg,
        source: "ESPN"
      }));
    });
    if (merged.length) {
      NEWS_ALL = merged; NEWS_UPDATED = "";
      NEWS_READY = true; NEWS_LOADED_AT = Date.now();
      renderNews();
    } else {
      NEWS_READY = true;
      if (box) box.innerHTML = `<div class="empty">暂时无法连接资讯源，请检查网络后重试。<br><button class="btn ghost" style="margin-top:8px" onclick="NEWS_READY=false;NEWS_LOADED_AT=0;loadNews()">重新加载</button></div>`;
    }
  } catch (e) {
    const b = $el("#newsList");
    if (b) b.innerHTML = '<div class="empty">资讯加载异常：' + escHtml(e && e.message ? e.message : String(e)) + '</div>';
  }
}
