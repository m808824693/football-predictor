# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-29 17:57:40`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2026-12-29 days=2 matches=23 beidan=59 results=23

[warn] 500 主赛程页抓取失败（<urlopen error _ssl.c:994: The handshake operation timed out>），切足彩网备用源
[info] 已切换足彩网备用源，解析 23 场
[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 143 matches (12 live), 45,562 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-30", "code": "BD6", "type": "beidan", "match": "布里斯托尔城 vs 斯托克城", "probs": [32.7, 22.6, 44.7], "lamH": 1.53, "lamA": 3.16}, {"salesDate": "2026-12-30", "code": "BD9", "type": "beidan", "match": "米德尔斯堡 vs 博尔顿", "probs": [51.8, 24.3, 23.9], "lamH": 2.27, "lamA": 0.57}, {"salesDate": "2026-12-29", "code": "BD10", "type": "beidan", "match": "米尔沃尔 vs 朴茨茅斯", "probs":`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 0, "changed": false, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 939, "wdlHitRate": 47.39, "avgBrier": 0.6627, "newBiasUpdates": 0, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
