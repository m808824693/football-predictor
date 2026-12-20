# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-20 19:53:51`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-20 days=2 matches=17 beidan=60 results=11

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 411 matches (15 live), 114,010 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-18", "code": "BD141", "score": "1:1"}, {"salesDate": "2026-12-19", "code": "BD141", "score": "1:1"}, {"salesDate": "2026-12-20", "code": "BD141", "score": "1:1"}, {"salesDate": "2026-12-20", "code": "周日001", "score": "1:1"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 1, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 686, "wdlHitRate": 47.23, "avgBrier": 0.6799, "newBiasUpdates": 5, "teamsLearned": 605, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
