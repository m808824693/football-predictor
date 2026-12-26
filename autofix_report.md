# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-26 22:40:42`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-26 days=3 matches=23 beidan=78 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 136 matches (0 live), 44,017 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-26", "code": "BD2", "score": "2:0"}, {"salesDate": "2026-12-26", "code": "BD3", "score": "2:1"}, {"salesDate": "2026-12-26", "code": "周六002", "score": "2:0"}, {"salesDate": "2026-12-26", "code": "周六003", "score": "1:0"}, {"salesDate": "2026-12-26", "code": "周六004", "score": "2:1"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 832, "wdlHitRate": 49.28, "avgBrier": 0.6569, "newBiasUpdates": 5, "teamsLearned": 626, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
