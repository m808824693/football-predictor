# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-19 06:41:03`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] 玩法页 tg 抓取失败，改用旧值兜底: <urlopen error _ssl.c:994: The handshake operation timed out>
[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 1 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 437 matches (2 live), 122,195 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-19", "code": "BD11", "score": "2:0"}, {"salesDate": "2026-12-19", "code": "BD29", "score": "1:0"}], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 5, "genSkipped": [], "scored": 21, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 522, "wdlHitRate": 51.34, "avgBrier": 0.6571, "newBiasUpdates": 28, "teamsLearned": 582, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
