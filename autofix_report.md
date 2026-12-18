# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-19 02:43:23`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 4 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 445 matches (16 live), 124,255 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-19", "code": "BD12", "type": "beidan", "match": "埃因霍温青年队 vs FC埃因霍温", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-19", "code": "BD13", "type": "beidan", "match": "瓦尔韦克 vs 阿贾克斯U21", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-19", "code": "BD14", "type": "beidan", "match": "布雷达 vs 罗达JC", "`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 48, "genSkipped": [], "scored": 4, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 494, "wdlHitRate": 51.21, "avgBrier": 0.6605, "newBiasUpdates": 8, "teamsLearned": 575, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
