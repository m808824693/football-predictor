# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-20 05:58:03`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-20 days=2 matches=20 beidan=65 results=13

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 404 matches (9 live), 111,758 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-19", "code": "周六019", "score": "0:3"}, {"salesDate": "2026-12-20", "code": "BD134", "score": "0:3"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 5, "genSkipped": [], "scored": 20, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 667, "wdlHitRate": 48.28, "avgBrier": 0.6721, "newBiasUpdates": 31, "teamsLearned": 602, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
