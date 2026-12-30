# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-31 05:45:54`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[warn] 北京单场未解析到在售场次，保留旧 beidan`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 183 matches (3 live), 56,932 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-29", "code": "BD46", "score": "1:3"}, {"salesDate": "2026-12-29", "code": "BD47", "score": "0:2"}, {"salesDate": "2026-12-30", "code": "BD46", "score": "1:3"}, {"salesDate": "2026-12-30", "code": "BD47", "score": "0:2"}, {"salesDate": "2026-12-30", "code": "周三003", "score": "1:3"}, {"salesDate": "2026-12-30", "code": "周三004", "score": "0:2"}, {"s`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1018, "wdlHitRate": 47.64, "avgBrier": 0.6582, "newBiasUpdates": 18, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
