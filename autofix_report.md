# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-16 20:11:42`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 231 matches (28 live), 65,803 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-16", "code": "周三003", "type": "jingcai", "match": "巴黎圣日尔曼 vs 马姆洛迪日落", "probs": [62.2, 18.7, 19.1], "lamH": 2.04, "lamA": 0.78}, {"salesDate": "2026-12-16", "code": "周三007", "type": "jingcai", "match": "PSV埃因霍温 vs 维迪斯", "probs": [42.3, 20.6, 37.1], "lamH": 1.54, "lamA": 1.38}], "scored": [{"salesDate": "2026-12-15", "code": "BD9", "score": "1:0"}, {"salesDate":`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 1, "genSkipped": [], "scored": 0, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 448, "wdlHitRate": 49.33, "avgBrier": 0.6725, "newBiasUpdates": 3, "teamsLearned": 561, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
