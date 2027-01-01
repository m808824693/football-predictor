# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-02 00:51:35`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 2 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 174 matches (24 live), 54,819 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2027-01-02", "code": "BD35", "type": "beidan", "match": "伯恩利 vs 谢菲联", "probs": [40.7, 26.1, 33.2], "lamH": 1.34, "lamA": 1.09}, {"salesDate": "2027-01-02", "code": "BD38", "type": "beidan", "match": "悉尼FC vs 布里斯班狮吼", "probs": [42.3, 24.5, 33.2], "lamH": 1.86, "lamA": 1.44}, {"salesDate": "2027-01-02", "code": "BD39", "type": "beidan", "match": "卡利亚里 vs 热那亚", "probs": `
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 3, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1053, "wdlHitRate": 47.39, "avgBrier": 0.6577, "newBiasUpdates": 2, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
