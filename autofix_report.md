# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-21 05:21:56`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-21 days=1 matches=5 beidan=8 results=19

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 306 matches (13 live), 83,297 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-21", "code": "BD178", "score": "3:2"}, {"salesDate": "2026-12-21", "code": "BD186", "score": "2:2"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 3, "genSkipped": [], "scored": 24, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 805, "wdlHitRate": 47.95, "avgBrier": 0.6663, "newBiasUpdates": 70, "teamsLearned": 624, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
