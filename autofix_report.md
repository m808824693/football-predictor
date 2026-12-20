# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-21 01:06:06`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-20 days=2 matches=7 beidan=24 results=17

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 2 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 307 matches (44 live), 84,042 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-21", "code": "BD182", "type": "beidan", "match": "阿拉维斯 vs 埃尔切", "probs": [50.9, 20.5, 28.6], "lamH": 1.72, "lamA": 1.08}, {"salesDate": "2026-12-21", "code": "BD183", "type": "beidan", "match": "赫塔菲 vs 莱万特", "probs": [50.3, 19.9, 29.8], "lamH": 1.78, "lamA": 1.18}, {"salesDate": "2026-12-21", "code": "BD184", "type": "beidan", "match": "安道尔FC vs 加的斯", "probs":`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 1, "genSkipped": [], "scored": 23, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 735, "wdlHitRate": 48.03, "avgBrier": 0.673, "newBiasUpdates": 49, "teamsLearned": 613, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
