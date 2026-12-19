# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-20 02:11:53`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 1 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 431 matches (48 live), 118,333 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-20", "code": "BD130", "type": "beidan", "match": "阿斯科利 vs 摩德纳", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-20", "code": "BD131", "type": "beidan", "match": "布鲁日B队 vs 法兰波垒斯", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-20", "code": "BD132", "type": "beidan", "match": "波鸿 vs 马格德堡", "probs`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 5, "genSkipped": [], "scored": 52, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 636, "wdlHitRate": 48.74, "avgBrier": 0.6691, "newBiasUpdates": 83, "teamsLearned": 589, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
