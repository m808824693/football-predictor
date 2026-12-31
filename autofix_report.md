# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-01 00:54:32`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 180 matches (5 live), 56,612 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2027-01-01", "code": "BD3", "type": "beidan", "match": "奥克兰FC vs 阿德莱德联", "probs": [40.5, 26.1, 33.4], "lamH": 1.34, "lamA": 1.12}, {"salesDate": "2027-01-01", "code": "BD4", "type": "beidan", "match": "西悉尼流浪者 vs 麦克阿瑟FC", "probs": [42.8, 25.1, 32.1], "lamH": 1.7, "lamA": 1.19}, {"salesDate": "2027-01-01", "code": "BD5", "type": "beidan", "match": "米尔沃尔 vs 狼队", "probs":`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 2, "genSkipped": [], "scored": 0, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1045, "wdlHitRate": 47.46, "avgBrier": 0.6574, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
