# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-30 00:55:43`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 15 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 174 matches (0 live), 54,516 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-30", "code": "BD2", "type": "beidan", "match": "雷克瑟姆 vs 布莱克本", "probs": [42.8, 25.4, 31.7], "lamH": 1.61, "lamA": 1.09}, {"salesDate": "2026-12-30", "code": "BD3", "type": "beidan", "match": "佩纳菲尔 vs 阿马兰迪", "probs": [41.2, 25.4, 33.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-30", "code": "BD4", "type": "beidan", "match": "卡萨比亚 vs 法马利康", "probs": [4`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 942, "wdlHitRate": 47.56, "avgBrier": 0.662, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
