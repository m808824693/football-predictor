# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-14 15:37:14`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-14 days=2 matches=7 beidan=18 results=34

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 361 matches (17 live), 101,288 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-14", "code": "周一001", "type": "jingcai", "match": "福伦丹 vs 埃因霍温FC", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-15", "code": "周二001", "type": "jingcai", "match": "阿德莱德联 vs 布里斯班狮吼", "probs": [10.4, 19.9, 69.8], "lamH": 0.3, "lamA": 1.8}], "scored": [{"salesDate": "2026-12-12", "code": "BD237", "score": "0:6"}, {"salesDate": "`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 19, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 409, "wdlHitRate": 49.14, "avgBrier": 0.6743, "newBiasUpdates": 87, "teamsLearned": 541, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
