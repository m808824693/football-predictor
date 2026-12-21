# 足球预测 · 数据中心

实时比分、竞彩赔率、串关计算器，以及基于泊松类模型的胜平负预测。预测仅供参考，不构成投注建议。

## 本地运行
```
python3 -m http.server 8000   # 打开 http://localhost:8000
```

## 结构
- `js/`、`css/`、`index.html`：网页
- `scripts/`：数据同步、预测生成、巡检
- `.github/workflows/`：定时任务
- `predictions_log.json`、`predictions_live_log.json`：预测记录

## 数据来源
中国竞彩网（sporttery）、ESPN，以及 `scripts/sync_*.py` 中列出的其他接口。

## 发布前检查
```
npm i jsdom && node scripts/preflight_check.js
```
改动需遵守 `CORE_RULES_LOCKED.md`。
