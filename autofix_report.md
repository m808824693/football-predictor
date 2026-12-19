# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-19 15:40:17`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-19 days=3 matches=35 beidan=161 results=5

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 430 matches (29 live), 118,893 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-19", "code": "周六007", "type": "jingcai", "match": "伯明翰 vs 西汉姆联", "probs": [60.8, 15.0, 24.1], "lamH": 2.86, "lamA": 1.48}, {"salesDate": "2026-12-20", "code": "周日007", "type": "jingcai", "match": "诺丁汉森林 vs 埃弗顿", "probs": [76.4, 13.1, 10.5], "lamH": 2.95, "lamA": 0.63}, {"salesDate": "2026-12-20", "code": "周日010", "type": "jingcai", "match": "弗赖堡 vs 斯图加特", "pro`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 6, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 529, "wdlHitRate": 51.23, "avgBrier": 0.6565, "newBiasUpdates": 6, "teamsLearned": 584, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
