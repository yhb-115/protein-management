# 更新日志（CHANGELOG）

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

## [v1.0.0] - 2026-12-29（期末发布版）

> 大版本发布：在 `v0.1.0` 脚手架基础上，6 个核心功能全部完成并通过测试（33/33），完成正式部署与发布。
> 完整变更对比：<https://github.com/yhb-115/protein-management/compare/v0.1.0...v1.0.0>

### 新增
- 后端接口：`PUT /api/users/me/goal` 修改每日目标（#3 / PR #24）、`GET /api/stats/weekly` 最近 7 天统计（#4 / PR #25）
- 前端页面：
  - 注册页 `RegisterView.vue`（确认密码、注册成功提示，PR #23）
  - 食物库页 `FoodsView.vue`（关键词搜索 + 分类筛选 + 表格，PR #28）
  - 目标设置页 `SettingsView.vue`（显示用户、修改每日目标，PR #29）
  - 历史统计页 `StatsView.vue`（ECharts 最近 7 天柱状图 + 目标横线 + 日期列表，接入真实 `statsApi.weekly()` 接口，PR #31）
- 页面状态：加载中 / 空数据 / 错误提示三类状态补全（#8 / PR #30）
- 单服务部署模式：`frontend/dist` 打包后由 FastAPI 直接托管，`/api/health` 健康检查
- 正式部署：公网 HTTPS 演示地址 + 启动步骤写入 `docs/部署记录.md`（PR #38 / PR #41）
- 测试与 CI：pytest 用例补齐到 14 条（移除 xfail，PR #27）；GitHub Actions CI 同时跑后端 pytest 与前端 `npm run build`

### 修复
- W04：添加食物成功提示的小数位与测试用例一致（`41g` → `41.0g`）（#36 / PR #39）
- W06：克数填 0 时清除上一条「请先选一种食物」旧提示，改为显示「克数要填一个大于 0 的数字」（#37 / PR #39）

### 文档
- `docs/数据库设计.md` 完善（#5 / PR #26）
- `docs/需求说明.md`（#16 / PR #32、PR #33）、`docs/用户手册.md`（#17 / PR #34）
- `docs/测试用例清单.md` / `docs/测试报告.md`（#12 / PR #35、复测记录 PR #40、W10 最终复测 33/33 通过）
- `docs/部署记录.md`：本地局域网兜底记录 + 正式公网部署记录（#14 / PR #38、PR #41）
- `README.md`：项目看板入口（PR #40）、v1.0.0 已完成状态更新
- 答辩材料：`答辩PPT.pptx`、`答辩演讲稿.docx`（#18 评论区附件）；离线演示整合包 `蛋白质管理系统-演示包.zip`

### 已知限制
- 免费公网隧道（Tunnelmole）带宽约 25 KB/s，首屏约 15–20 秒；仅作演示用途
- 历史统计图的「目标横线」在当天数据较小时可能超出 Y 轴自动范围而不显示（不影响 7 天柱状图与当天摄入量读数）

## [v0.1.0] - 2026-12-21（脚手架版）

### 新增
- 后端 FastAPI 工程骨架：`config.py`、`db.py`、`security.py`、`schemas.py`、`deps.py`、`main.py`
- 认证接口：`POST /api/auth/register`、`POST /api/auth/login`（密码哈希 + JWT）
- 用户接口：`GET /api/users/me`
- 食物库接口：`GET /api/foods`（关键词 + 分类筛选）
- 饮食记录接口：`GET /api/intake`、`POST /api/intake`、`DELETE /api/intake/{id}`（按用户隔离）
- 前端 Vue 3 + Vite 工程：路由与登录守卫、`api.js` 请求封装、登录页、今日记录页（进度条 / 食物选择 / 记录列表）
- 组员任务模板（带 TODO 说明）：`PUT /api/users/me/goal`、`GET /api/stats/weekly`、食物库页、目标设置页、注册页、历史统计页
- pytest 测试 12 条 + 2 条待组员实现（xfail）
- GitHub Actions CI、PR 模板、`.gitignore`、README、LICENSE
- `database/init_db.py` 支持环境变量 `PROTEIN_DB_PATH`（测试用）

### 待完成
- `PUT /api/users/me/goal`（陈梓东，Issue #08）
- `GET /api/stats/weekly`（陈梓东，Issue #09）
- 食物库页（何鑫培，Issue #11）、目标设置页（何鑫培，Issue #12）
- 注册页（李乐，Issue #14）、历史统计页（罗巧敏，Issue #15）