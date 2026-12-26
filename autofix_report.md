# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-26 15:58:26`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-26 days=3 matches=27 beidan=83 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 136 matches (13 live), 43,933 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-26", "code": "周六001", "type": "jingcai", "match": "西悉尼漫步者 vs 纽卡斯尔喷气机", "probs": [49.8, 21.1, 29.2], "lamH": 4.14, "lamA": 2.05}, {"salesDate": "2026-12-26", "code": "周六002", "type": "jingcai", "match": "阿斯顿维拉 vs 利兹联", "probs": [44.2, 27.0, 28.9], "lamH": 1.36, "lamA": 0.67}, {"salesDate": "2026-12-26", "code": "周六003", "type": "jingcai", "match": "谢菲尔德联 vs 米德尔`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 63, "genSkipped": [], "scored": 6, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 826, "wdlHitRate": 48.91, "avgBrier": 0.6586, "newBiasUpdates": 6, "teamsLearned": 626, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
