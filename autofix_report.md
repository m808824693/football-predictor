# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-17 17:30:32`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-17 days=2 matches=16 beidan=18 results=19

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 361 matches (19 live), 100,160 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-17", "code": "周四001", "type": "jingcai", "match": "贝尔格莱德红星 vs 特拉布宗体育", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-17", "code": "周四002", "type": "jingcai", "match": "特温特 vs 阿拉木图凯拉特", "probs": [67.2, 20.9, 12.0], "lamH": 1.71, "lamA": 0.35}, {"salesDate": "2026-12-17", "code": "周四003", "type": "jingcai", "match": "中日德兰 vs 斯普`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 13, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 457, "wdlHitRate": 49.45, "avgBrier": 0.6699, "newBiasUpdates": 1, "teamsLearned": 564, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
