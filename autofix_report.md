# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-16 08:59:28`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 230 matches (6 live), 65,820 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-16", "code": "BD9", "type": "beidan", "match": "鹿岛鹿角 vs 町田泽维亚", "probs": [22.4, 27.4, 50.2], "lamH": 0.51, "lamA": 1.1}, {"salesDate": "2026-12-16", "code": "BD10", "type": "beidan", "match": "大阪钢巴 vs 柏太阳神", "probs": [41.9, 23.6, 34.4], "lamH": 1.23, "lamA": 1.04}, {"salesDate": "2026-12-16", "code": "BD11", "type": "beidan", "match": "巴黎圣日耳曼 vs 马梅洛迪日落", "prob`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 4, "genSkipped": [], "scored": 7, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 445, "wdlHitRate": 49.66, "avgBrier": 0.6707, "newBiasUpdates": 12, "teamsLearned": 560, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
