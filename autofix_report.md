# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-28 15:32:16`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-28 days=2 matches=5 beidan=4 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 155 matches (6 live), 49,181 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-29", "code": "周二001", "type": "jingcai", "match": "墨尔本胜利 vs 惠灵顿凤凰", "probs": [27.4, 26.1, 46.5], "lamH": 0.47, "lamA": 1.91}], "scored": [], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 933, "wdlHitRate": 47.37, "avgBrier": 0.6629, "newBiasUpdates": 0, "teamsLearned": 627, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
