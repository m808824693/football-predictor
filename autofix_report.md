# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2027-01-02 01:41:21`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2027-01-01 days=3 matches=33 beidan=84 results=23

[warn] 玩法页 score 抓取失败，改用旧值兜底: <urlopen error _ssl.c:994: The handshake operation timed out>
[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 1 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 174 matches (2 live), 54,833 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-31", "code": "BD6", "score": "2:1"}, {"salesDate": "2026-12-31", "code": "BD8", "score": "1:1"}, {"salesDate": "2027-01-01", "code": "BD10", "score": "3:0"}, {"salesDate": "2027-01-01", "code": "BD12", "score": "3:1"}, {"salesDate": "2027-01-01", "code": "BD6", "score": "2:1"}, {"salesDate": "2027-01-01", "code": "BD7", "score": "1:2"}, {"salesDa`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 5, "genSkipped": [], "scored": 19, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1085, "wdlHitRate": 47.28, "avgBrier": 0.6563, "newBiasUpdates": 32, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
