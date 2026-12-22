# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-22 08:18:52`

- 版本一致性校验与对齐：`20261221-202`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：⚠️ `[warn] 500 主赛程页未解析到在售场次，切足彩网备用源
[fatal] 足彩网备用源也失败: 足彩网主页未解析到在售场次，退出不写文件`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 129 matches (1 live), 39,232 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [], "scored": [{"salesDate": "2026-12-18", "code": "BD203", "score": "0:2"}, {"salesDate": "2026-12-18", "code": "BD205", "score": "3:4"}, {"salesDate": "2026-12-19", "code": "BD203", "score": "0:2"}, {"salesDate": "2026-12-19", "code": "BD205", "score": "3:4"}, {"salesDate": "2026-12-20", "code": "BD203", "score": "0:2"}, {"salesDate": "2026-12-20", "code": "BD205", "score": "3:4"},`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 1, "genSkipped": [], "scored": 7, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 820, "wdlHitRate": 48.9, "avgBrier": 0.6593, "newBiasUpdates": 20, "teamsLearned": 626, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
