# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-01 11:57:55`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2027-01-01 days=3 matches=41 beidan=116 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 180 matches (0 live), 56,878 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2027-01-02", "code": "周六001", "type": "jingcai", "match": "悉尼FC vs 布里斯班狮吼", "probs": [42.3, 24.5, 33.2], "lamH": 1.86, "lamA": 1.44}, {"salesDate": "2027-01-02", "code": "周六002", "type": "jingcai", "match": "卡利亚里 vs 热那亚", "probs": [36.0, 34.2, 29.8], "lamH": 0.36, "lamA": 0.28}, {"salesDate": "2027-01-02", "code": "周六003", "type": "jingcai", "match": "巴列卡诺 vs 马德里竞技", `
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1047, "wdlHitRate": 47.37, "avgBrier": 0.6577, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
