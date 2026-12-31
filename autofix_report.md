# 每小时全站自动巡检与修复报告

- 巡检时间（北京时间）：`2026-12-31 18:52:53`

- 版本一致性校验与对齐：`20261226-205`
- JSON 缓存结构检查与修复：全部完好
- 同步 matches.json（竞足+北单）：✅ `updated: salesDate=2027-01-01 days=1 matches=9 beidan=118 results=23

[warn] 500 主赛程页抓取失败（<urlopen error _ssl.c:994: The handshake operation timed out>），切足彩网备用源
[info] 已切换足彩网备用源，解析 9 场
[warn] sporttery 官方接口核验跳过: HTTP Error 567: Unknown Status`
- 同步 live_now.json（3日赛程+赛果）：✅ `Wrote /home/runner/work/football-predictor/football-predictor/live_now.json: 183 matches (1 live), 57,025 bytes`
- 每小时刷新竞足+北单3日预测与赛果评分：✅ `{"generated": [{"salesDate": "2026-12-31", "code": "BD6", "type": "beidan", "match": "伯明翰 vs 朴茨茅斯", "probs": [46.2, 22.7, 31.2], "lamH": 2.81, "lamA": 1.7}], "scored": [], "skipped": [], "changed": true}`
- 每小时刷新全量48h预测与赛果评分：✅ `{"generated": 0, "genSkipped": [], "scored": 1, "changed": true, "slugs": 57}`
- 公开预测模型检索与 Brier/偏置自学习优化：✅ `{"totalScored": 1044, "wdlHitRate": 47.41, "avgBrier": 0.6577, "newBiasUpdates": 1, "teamsLearned": 628, "optImproved": false, "calS": 0.6, "publicReposFound": 12}`
- 全站语法与锁死核心规则门禁：✅ PASS
