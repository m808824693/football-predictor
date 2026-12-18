# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-18 08:24:06`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-18 days=1 matches=8 beidan=16 results=9

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[warn] 北京单场未解析到在售场次，保留旧 beidan`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 453 matches (1 live), 127,309 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-18", "code": "BD22", "score": "4:0"}, {"salesDate": "2026-12-18", "code": "BD24", "score": "6:0"}, {"salesDate": "2026-12-18", "code": "BD27", "score": "2:0"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 486, "wdlHitRate": 51.03, "avgBrier": 0.6596, "newBiasUpdates": 25, "teamsLearned": 573, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
