# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-27 03:41:11`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-26 days=3 matches=11 beidan=28 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 1 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 181 matches (0 live), 56,796 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-26", "code": "BD53", "score": "1:1"}, {"salesDate": "2026-12-26", "code": "周六016", "score": "1:1"}, {"salesDate": "2026-12-27", "code": "BD53", "score": "1:1"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 889, "wdlHitRate": 47.81, "avgBrier": 0.6618, "newBiasUpdates": 3, "teamsLearned": 627, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
