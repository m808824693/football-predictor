# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-18 14:24:42`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 451 matches (6 live), 126,793 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-19", "code": "周六001", "type": "jingcai", "match": "水户蜀葵 vs 东京FC", "probs": [42.2, 23.6, 34.3], "lamH": 1.24, "lamA": 1.04}, {"salesDate": "2026-12-19", "code": "周六002", "type": "jingcai", "match": "长崎航海 vs 浦和红钻", "probs": [45.6, 22.5, 31.9], "lamH": 1.4, "lamA": 1.04}, {"salesDate": "2026-12-19", "code": "周六003", "type": "jingcai", "match": "神户胜利船 vs 横滨水手", "p`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 486, "wdlHitRate": 51.03, "avgBrier": 0.6596, "newBiasUpdates": 0, "teamsLearned": 573, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
