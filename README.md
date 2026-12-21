# ⚽ 足球预测 · 数据中心

> 看见比赛背后的概率。一个纯前端、免服务器的足球数据 + 预测 + 竞彩分析站。

线上地址：<https://shum1002.github.io/football-predictor/>

## 这是什么

一个面向球迷与竞彩分析者的足球数据站点，把「实时比分 / 赛程 / 积分榜 / 竞彩赔率 / 串关计算器 / 泊松系预测模型」整合在一个 PWA 里，**只做数据分析，不提供下单**。

- **比赛**：全球联赛实时比分、今日赛程、完赛赛果，支持收藏关注
- **数据**：40+ 联赛积分榜、球队搜索、近况与赛程
- **竞猜**：竞彩胜平负 / 让球 / 比分 / 总进球 / 半全场赔率，含初盘涨跌
- **预测**：Dixon-Coles + 双变量泊松 + 负二项三模型融合，叠加 Club Elo / Pi-Rating
- **计算器**：混合过关 / 猜比分 / 总进球 / 半全场串关测算

## 技术栈

| 层 | 说明 |
|---|---|
| 前端 | 原生 HTML/CSS/JS，无框架，单页应用（hash 路由） |
| 部署 | GitHub Pages（主站）+ Cloudflare Pages 配置（`_headers`） |
| 数据源 | ESPN 免密钥兜底 → BSD Token → API-Football → 雷速/DS 等多级降级 |
| 离线 | PWA（Service Worker + manifest），核心资源可离线秒开 |
| 自动化 | GitHub Actions 定时同步、交叉校验、自修复（见 `.github/workflows/`） |

## 数据源（免费优先）

- **ESPN 公开接口**（免密钥）：比分、赛程、新闻、比赛事件时间轴，1–2 分钟延迟
- **BSD Token**（免费 7500 次/天）：中超 / 日职 / 五大联赛直播列表
- **API-Football**（免费 100 次/天）：详情 / 近况 / 预测交叉核对

不填任何 Key 时自动启用 ESPN + OpenLigaDB 兜底，站内「⚙️ 接口设置」可填入自有 Key 解锁更多联赛。

## 本地运行

纯静态站，任意静态服务器即可：

```bash
git clone https://github.com/shum1002/football-predictor.git
cd football-predictor
python -m http.server 8080
# 打开 http://localhost:8080
```

## 目录结构

```
├── index.html            # 单页应用入口
├── calculator.html       # 串关计算器（独立页）
├── css/app.css           # 全站样式（深浅双主题）
├── js/
│   ├── app_core.js       # 核心逻辑（多数据源聚合）
│   ├── predict_engine.js # 预测模型
│   ├── views_detail.js   # 详情视图
│   └── ...
├── data/                 # 中英字典等静态数据
├── functions/api/        # Cloudflare Functions 后端
├── scripts/              # 数据同步与自修复脚本
└── *.json                # 各类降级缓存数据
```

## 免责声明

本站所有数据仅供参考与学习交流，**不构成任何投注建议**。竞彩赔率以官方最新 SP 为准，理性购彩、量力而行。
