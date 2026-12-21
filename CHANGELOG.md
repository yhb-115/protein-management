# 更新日志（CHANGELOG）

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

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