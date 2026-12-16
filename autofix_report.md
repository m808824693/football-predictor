# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-17 05:36:59`

- 版本一致性校验与对齐：`20261213-198`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：⚠️ `[warn] 500 主赛程页未解析到在售场次，切足彩网备用源
[fatal] 足彩网备用源也失败: 足彩网主页未解析到在售场次，退出不写文件`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 373 matches (17 live), 103,695 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-17", "code": "BD11", "type": "beidan", "match": "巴黎圣日耳曼 vs 马梅洛迪日落", "probs": [48.8, 21.1, 30.1], "lamH": 1.61, "lamA": 1.09}, {"salesDate": "2026-12-17", "code": "BD12", "type": "beidan", "match": "阿特罗米托斯 vs 雅典AEK", "probs": [41.5, 22.0, 36.5], "lamH": 1.37, "lamA": 1.23}, {"salesDate": "2026-12-17", "code": "BD13", "type": "beidan", "match": "卡斯特利翁 vs 阿尔瓦塞特",`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 24, "genSkipped": [], "scored": 8, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 456, "wdlHitRate": 49.56, "avgBrier": 0.6692, "newBiasUpdates": 8, "teamsLearned": 564, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
