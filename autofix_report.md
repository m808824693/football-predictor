# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-03 00:43:00`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 10 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 157 matches (19 live), 51,450 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2027-01-03", "code": "BD66", "type": "beidan", "match": "罗马 vs 弗罗西诺内", "probs": [38.8, 25.6, 35.6], "lamH": 1.34, "lamA": 1.38}, {"salesDate": "2027-01-03", "code": "BD68", "type": "beidan", "match": "皇家社会 vs 奥萨苏纳", "probs": [46.0, 24.9, 29.1], "lamH": 1.92, "lamA": 0.95}, {"salesDate": "2027-01-03", "code": "BD69", "type": "beidan", "match": "巴拉多利德 vs 布尔戈斯", "probs":`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 3, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1116, "wdlHitRate": 47.94, "avgBrier": 0.6521, "newBiasUpdates": 10, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
