# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-14 01:18:54`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 3 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 357 matches (61 live), 100,322 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-14", "code": "BD244", "type": "beidan", "match": "皇家社会 vs 赫塔菲", "probs": [52.6, 20.3, 27.2], "lamH": 1.76, "lamA": 1.04}, {"salesDate": "2026-12-14", "code": "BD245", "type": "beidan", "match": "科尔多瓦 vs 卡斯特利翁", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-14", "code": "BD246", "type": "beidan", "match": "马略卡 vs 布尔戈斯", "probs`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 15, "genSkipped": [], "scored": 0, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 322, "wdlHitRate": 49.38, "avgBrier": 0.6861, "newBiasUpdates": 76, "teamsLearned": 464, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
