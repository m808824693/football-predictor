# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-13 10:41:02`

- 版本一致性校验与对齐：`20261213-185`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-13 days=2 matches=25 beidan=108 results=31`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 473 matches (29 live), 133,048 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-13", "code": "BD170", "type": "beidan", "match": "横滨水手 vs 长崎航海", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-13", "code": "BD171", "type": "beidan", "match": "山形山神 vs 八户于南乡", "probs": [44.5, 21.2, 34.4], "lamH": 1.52, "lamA": 1.24}, {"salesDate": "2026-12-13", "code": "BD173", "type": "beidan", "match": "冈山绿雉 vs 柏太阳神", "pro`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 13, "genSkipped": [], "scored": 0, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 246, "wdlHitRate": 47.15, "avgBrier": 0.7184, "newBiasUpdates": 130, "teamsLearned": 386, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
