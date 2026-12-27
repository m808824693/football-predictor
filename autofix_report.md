# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-28 00:43:22`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 1 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 155 matches (4 live), 49,049 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-28", "code": "BD75", "type": "beidan", "match": "根特 vs 安特卫普", "probs": [44.1, 25.2, 30.7], "lamH": 1.74, "lamA": 1.04}, {"salesDate": "2026-12-28", "code": "BD76", "type": "beidan", "match": "费尔格拉斯 vs 科英布拉大学", "probs": [41.2, 25.4, 33.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-28", "code": "BD77", "type": "beidan", "match": "桑普多利亚 vs 维罗纳", "probs"`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 7, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 917, "wdlHitRate": 47.22, "avgBrier": 0.6635, "newBiasUpdates": 11, "teamsLearned": 627, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
