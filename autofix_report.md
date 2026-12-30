# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-31 00:52:35`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `no change

[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status
[carry] 结转未开赛旧场次 8 场`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 183 matches (0 live), 56,948 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-31", "code": "BD44", "type": "beidan", "match": "本菲卡B队 vs 里斯本竞技B队", "probs": [41.2, 25.4, 33.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-31", "code": "BD45", "type": "beidan", "match": "费伦斯 vs 通德拉", "probs": [41.2, 25.4, 33.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-31", "code": "BD46", "type": "beidan", "match": "考文垂 vs 布伦特福德", "probs`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 1, "genSkipped": [], "scored": 0, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1000, "wdlHitRate": 47.5, "avgBrier": 0.6606, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
