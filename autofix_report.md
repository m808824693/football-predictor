# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-03 01:37:43`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 7 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 157 matches (5 live), 51,478 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2027-01-02", "code": "BD45", "score": "2:0"}, {"salesDate": "2027-01-02", "code": "BD47", "score": "2:1"}, {"salesDate": "2027-01-02", "code": "BD49", "score": "0:1"}, {"salesDate": "2027-01-02", "code": "周六006", "score": "2:0"}, {"salesDate": "2027-01-02", "code": "周六008", "score": "0:1"}, {"salesDate": "2027-01-02", "code": "周六009", "score": "2:1"}], "`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 12, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1142, "wdlHitRate": 48.16, "avgBrier": 0.6495, "newBiasUpdates": 26, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
