# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-29 00:56:47`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 3 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 143 matches (0 live), 45,864 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-29", "code": "BD81", "type": "beidan", "match": "马里迪莫 vs 布拉加", "probs": [41.4, 24.8, 33.8], "lamH": 1.69, "lamA": 1.4}, {"salesDate": "2026-12-29", "code": "BD82", "type": "beidan", "match": "吉尔维森特 vs 阿罗卡", "probs": [42.4, 25.9, 31.7], "lamH": 1.47, "lamA": 1.0}, {"salesDate": "2026-12-29", "code": "BD83", "type": "beidan", "match": "波尔图 vs 马德拉国民", "probs": [4`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 935, "wdlHitRate": 47.38, "avgBrier": 0.6629, "newBiasUpdates": 0, "teamsLearned": 627, "optImproved": false, "calS": 0.6, "publicReposFound": 0}`
- 全站语法与锁死核心规则门禁：✅ PASS
