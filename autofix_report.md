# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-31 10:55:58`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-31 days=1 matches=1 beidan=119 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 183 matches (1 live), 57,129 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-31", "code": "BD1", "type": "beidan", "match": "中央海岸水手 vs 墨尔本城", "probs": [33.5, 27.2, 39.3], "lamH": 0.74, "lamA": 1.33}, {"salesDate": "2026-12-31", "code": "BD2", "type": "beidan", "match": "费尔格拉斯 vs 阿马多拉之星", "probs": [43.5, 25.2, 31.3], "lamH": 1.7, "lamA": 1.09}, {"salesDate": "2026-12-31", "code": "BD3", "type": "beidan", "match": "奥克兰FC vs 阿德莱德联", "prob`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1041, "wdlHitRate": 47.45, "avgBrier": 0.6577, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
