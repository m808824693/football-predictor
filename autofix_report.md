# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-18 00:23:51`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 8 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 454 matches (5 live), 127,573 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-18", "code": "BD20", "type": "beidan", "match": "康斯文格 vs 汉坎", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-18", "code": "BD21", "type": "beidan", "match": "普沃茨克 vs 波兹南莱赫", "probs": [38.4, 21.4, 40.2], "lamH": 1.34, "lamA": 1.38}, {"salesDate": "2026-12-18", "code": "BD22", "type": "beidan", "match": "亚特兰大 vs 米亚尔比", "probs": `
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 57, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 458, "wdlHitRate": 49.34, "avgBrier": 0.6711, "newBiasUpdates": 1, "teamsLearned": 564, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
