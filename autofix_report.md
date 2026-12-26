# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-27 00:43:02`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-26 days=3 matches=12 beidan=32 results=23

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 2 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 181 matches (47 live), 56,668 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-27", "code": "BD52", "type": "beidan", "match": "旧海弗莱鲁汶 vs 韦斯特洛", "probs": [40.8, 25.9, 33.3], "lamH": 1.4, "lamA": 1.15}, {"salesDate": "2026-12-27", "code": "BD53", "type": "beidan", "match": "赫尔城 vs 利物浦", "probs": [50.0, 24.0, 26.0], "lamH": 2.35, "lamA": 0.8}, {"salesDate": "2026-12-27", "code": "BD54", "type": "beidan", "match": "基尔马诺克 vs 流浪者", "probs": [`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 836, "wdlHitRate": 49.4, "avgBrier": 0.6564, "newBiasUpdates": 0, "teamsLearned": 626, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
