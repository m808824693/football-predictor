"use strict";
/* 资讯模块自包含 DOM 与 HTML 转义助手，避免懒加载时序影响 app_core 顶层 const */
const $el = id => document.getElementById(String(id).replace(/^#/, "")); /* 调用处传 "#newsList"，getElementById 需去掉 #，否则恒为 null、资讯永远转圈 */
const escHtml = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
/* ---------- 资讯模块：ESPN 免费新闻流（免密钥） ---------- */
const NEWS_LEAGUES = [
  { code: "ENG.1", cn: "英超" },
  { code: "ESP.1", cn: "西甲" },
  { code: "ITA.1", cn: "意甲" },
  { code: "GER.1", cn: "德甲" },
  { code: "FRA.1", cn: "法甲" },
  { code: "UEFA.CHAMPIONS", cn: "欧冠" }
];
let NEWS_ALL = [];
let NEWS_READY = false;
let NEWS_LOADED_AT = 0;
let NEWS_FILTER = "all";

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
  const img = a.images && a.images[0] && a.images[0].url;
  const url = (a.links && a.links.web && a.links.web.href) || ("https://www.espn.com/soccer/story/_/id/" + a.id);
  const t = newsTime(a.lastModified || a.published);
  const lg = a._lg || "";
  const by = a.byline ? escHtml(a.byline) + " · " : "";
  return `<a class="newscard" href="${escHtml(url)}" target="_blank" rel="noopener noreferrer">
    ${img ? `<span class="news-img"><img src="${escHtml(img)}" alt="" loading="lazy" onerror="this.parentElement.style.display='none'"></span>` : ""}
    <span class="news-body">
      <span class="news-top">${lg ? `<span class="news-lg">${escHtml(lg)}</span>` : ""}<span class="news-t">${escHtml(t)}</span></span>
      <span class="news-h">${escHtml(a.headline || "")}</span>
      ${a.description ? `<span class="news-d">${escHtml(a.description)}</span>` : ""}
      <span class="news-meta">${by}ESPN</span>
    </span>
  </a>`;
}

function renderNews() {
  try {
    const box = $el("#newsList");
    if (!box) return;
    const list = NEWS_FILTER === "all" ? NEWS_ALL : NEWS_ALL.filter(a => a._lg === NEWS_FILTER);
    if (!list.length) {
      box.innerHTML = `<div class="empty">${NEWS_READY ? "暂无相关资讯" : "加载足球资讯…"}</div>`;
      return;
    }
    const html = list.map(newsCardHtml).join("");
    box.innerHTML = `<div class="news-src">来源：ESPN 全球足球新闻 · 免密钥 · 约 10 分钟缓存</div>` + html;
  } catch (e) {
    const b = $el("#newsList");
    if (b) b.innerHTML = '<div class="empty">资讯渲染异常：' + escHtml(e && e.message ? e.message : String(e)) + ' | ' + escHtml((e && e.stack || "").slice(0, 200)) + '</div>';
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
    const cached = typeof cacheGet === "function" ? cacheGet("espn_news", 10 * 60 * 1000) : null;
    if (cached && cached.length) {
      NEWS_ALL = cached; NEWS_READY = true; NEWS_LOADED_AT = Date.now(); renderNews();
    }
    const settled = await Promise.allSettled(NEWS_LEAGUES.map(async lg => {
      const r = await fetchT(`https://site.api.espn.com/apis/site/v2/sports/soccer/${lg.code}/news?limit=18`, {}, 9000);
      if (!r.ok) throw new Error("HTTP " + r.status);
      const j = await r.json();
      return (j.articles || []).map(a => Object.assign({}, a, { _lg: lg.cn }));
    }));
    const merged = [], seen = new Set();
    settled.forEach(res => {
      if (res.status === "fulfilled" && Array.isArray(res.value)) res.value.forEach(a => {
        if (a && a.id && !seen.has(a.id)) { seen.add(a.id); merged.push(a); }
      });
    });
    merged.sort((a, b) => (new Date(b.lastModified || b.published || 0)) - (new Date(a.lastModified || a.published || 0)));
    if (merged.length) {
      NEWS_ALL = merged; NEWS_READY = true; NEWS_LOADED_AT = Date.now();
      if (typeof cacheSet === "function") cacheSet("espn_news", merged);
      renderNews();
    } else if (!NEWS_READY) {
      NEWS_READY = true;
      if (box) box.innerHTML = `<div class="empty">暂时无法连接 ESPN 资讯源，请检查网络后重试。<br><button class="btn ghost" style="margin-top:8px" onclick="NEWS_READY=false;NEWS_LOADED_AT=0;loadNews()">重新加载</button></div>`;
    } else {
      renderNews();
    }
  } catch (e) {
    const b = $el("#newsList");
    if (b) b.innerHTML = '<div class="empty">资讯加载异常：' + escHtml(e && e.message ? e.message : String(e)) + ' | ' + escHtml((e && e.stack || "").slice(0, 220)) + '</div>';
  }
}
