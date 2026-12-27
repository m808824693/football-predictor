# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-27 09:59:46`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-27 days=2 matches=10 beidan=27 results=23

[warn] 玩法页 tg 抓取失败，改用旧值兜底: <urlopen error _ssl.c:994: The handshake operation timed out>
[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 180 matches (4 live), 55,789 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [], "skipped": [], "changed": false}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 897, "wdlHitRate": 47.6, "avgBrier": 0.6622, "newBiasUpdates": 0, "teamsLearned": 627, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
