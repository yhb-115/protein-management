# 蛋白质管理系统（大学生早餐蛋白质计算与评估系统）

> A1 队 · 佛山职业技术学院 · 26 级人工智能 1 班 / 2 班 · 小组项目
> 把命令行版「蛋白质管理」升级为多用户可用的 Web 系统：**记录每天吃了什么、算蛋白质、看目标进度**。
>
> 项目看板：[蛋白质管理系统项目看板](https://github.com/users/lile9178/projects/1/views/1)
> 发布版本：[v1.0.0](https://github.com/yhb-115/protein-management/releases/tag/v1.0.0) · [更新日志 CHANGELOG](CHANGELOG.md) · [部署记录](docs/部署记录.md)

![状态](https://img.shields.io/badge/version-v1.0.0-brightgreen) ![Python](https://img.shields.io/badge/Python-3.13-blue) ![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688) ![Vue](https://img.shields.io/badge/Frontend-Vue%203-42b883)

## 项目简介

很多人健身 / 增肌时想知道「今天蛋白质吃够了没有」，但查食物成分表、按克数换算很麻烦。本项目提供一个网页版工具：

- 内置 51 种常见食物（来自《中国食物成分表》数据，每 100g 蛋白质含量）
- 选食物 + 填克数，自动算出这顿含多少蛋白质，并累加到今日总量
- 对比每日目标显示进度条，还差多少克一目了然
- 每个用户有自己的账号和记录，互不干扰

## 功能清单

| 模块 | 功能 | 状态 |
|---|---|---|
| 账号 | 注册、登录（JWT 鉴权，密码哈希存储） | ✅ 已完成 |
| 今日记录 | 进度条、添加食物（按分类分组）、删除记录、实时总量 | ✅ 已完成 |
| 食物库 | 51 种食物列表、关键词搜索、分类筛选 | ✅ 已完成（#6 / PR #28） |
| 目标设置 | 查看用户名、修改每日蛋白质目标 | ✅ 已完成（#7 / PR #29） |
| 历史统计 | 最近 7 天摄入量柱状图 + 目标横线 + 日期列表（接入真实周统计接口） | ✅ 已完成（#10 / PR #31） |

## 技术栈

- **后端**：Python 3.13、FastAPI、Uvicorn、PyJWT、SQLite（Python 自带 `sqlite3`）
- **前端**：Vue 3、Vite、Vue Router、axios、ECharts
- **测试**：pytest + FastAPI TestClient，GitHub Actions 自动运行
- **部署**：`npm run build` 后由 FastAPI 直接托管前端静态文件，一个进程搞定

## 目录结构

```
├─ backend/                 # 后端（FastAPI）
│  ├─ app/
│  │  ├─ main.py            # 入口：CORS、挂路由、托管前端
│  │  ├─ config.py          # 配置：数据库路径、JWT 密钥
│  │  ├─ db.py              # get_conn()：打开 SQLite 连接
│  │  ├─ security.py        # 密码哈希、生成 / 校验 JWT
│  │  ├─ schemas.py         # Pydantic 请求体校验
│  │  ├─ deps.py            # get_current_user：从 token 识别当前用户
│  │  └─ routers/           # 各模块接口：auth / users / foods / intake / stats
│  ├─ tests/                # pytest 接口测试
│  ├─ requirements.txt
│  └─ .env.example
├─ frontend/                # 前端（Vue 3 + Vite）
│  └─ src/
│     ├─ api.js             # axios 封装 + 各个接口函数
│     ├─ router/index.js    # 路由 + 登录守卫
│     ├─ views/             # Login / Register / Today / Foods / Stats / Settings
│     ├─ components/        # ProgressBar / FoodPicker / IntakeList
│     └─ styles.css         # 全站样式（含手机适配）
├─ database/
│  ├─ init_db.py            # 一键建库：三张表 + 51 种食物 + 演示用户
│  └─ protein.db            # 运行后生成，不提交到 Git
├─ docs/                    # 各类文档
├─ .github/workflows/ci.yml # CI：自动跑测试和前端构建
├─ main.py                  # 旧版命令行程序（保留作为学习记录）
└─ README.md
```

## 快速开始（本地运行）

> 环境要求：Python 3.11+（推荐 3.13）、Node.js 20+（推荐 22/26）。以下命令在仓库根目录执行。

### 1. 后端

```powershell
# 进入 backend，安装依赖（第一次需要，之后不用重复）
cd backend
pip install -r requirements.txt

# 初始化数据库（如果 database/protein.db 不存在，启动时也会自动建）
python ..\database\init_db.py

# 启动后端
uvicorn app.main:app --reload
```

启动成功后可访问：

- 接口文档（可直接在网页里点按钮测试）：<http://127.0.0.1:8000/docs>
- 健康检查：<http://127.0.0.1:8000/api/health>

### 2. 前端（开发模式）

另开一个终端：

```powershell
cd frontend
npm install        # 第一次需要
npm run dev        # 打开 http://localhost:5173
```

### 3. 只想看成品（单服务模式）

```powershell
cd frontend
npm install
npm run build      # 生成 frontend/dist
# 回到 backend 启动 uvicorn，然后直接打开 http://127.0.0.1:8000
```

### 演示账号

| 用户名 | 密码 |
|---|---|
| `demo` | `demo` |

也可以直接在前端注册页 / 调 `POST /api/auth/register` 注册新账号。

## 接口文档

启动后端后打开 <http://127.0.0.1:8000/docs>，FastAPI 自动生成的在线文档列出了全部接口、参数和返回格式，并可直接测试（登录接口拿到 `access_token` 后点右上角 **Authorize** 填入即可访问需要登录的接口）。

| 方法 | 路径 | 说明 | 是否需登录 |
|---|---|---|---|
| GET | `/api/health` | 健康检查 | 否 |
| POST | `/api/auth/register` | 注册 | 否 |
| POST | `/api/auth/login` | 登录，返回 token | 否 |
| GET | `/api/users/me` | 当前用户信息 | 是 |
| PUT | `/api/users/me/goal` | 修改每日目标 | 是 |
| GET | `/api/foods?keyword=&category=` | 食物列表 / 搜索 / 分类 | 是 |
| GET | `/api/intake?date=YYYY-MM-DD` | 某天记录 + 总蛋白质 | 是 |
| POST | `/api/intake` | 添加饮食记录 | 是 |
| DELETE | `/api/intake/{id}` | 删除一条记录 | 是 |
| GET | `/api/stats/weekly?end=YYYY-MM-DD` | 最近 7 天统计 | 是 |

## 运行测试

```powershell
cd backend
python -m pytest -q
```

测试使用临时数据库（由 `init_db.py` 现场生成），不会影响 `database/protein.db`。

## 团队分工（A1 队 · 6 人）

| 代号 | 姓名 | 班级 | 角色 | 每周投入 | 负责内容 |
|---|---|---|---|---|---|
| A | 叶浩彬 | 26 人工智能 1 班 | 队长 / 核心开发 | 3 小时以上 | 仓库、数据库、后端全部接口、前端核心页、测试、CI、部署、发布、审 PR |
| B | 陈梓东 | 26 人工智能 1 班 | 核心开发 | 3 小时以上 | `routers/users.py` 改目标、`routers/stats.py` 7 天统计、`docs/数据库设计.md` |
| C | 何鑫培 | 26 人工智能 2 班 | 核心开发 | 3 小时以上 | `views/FoodsView.vue` 食物库页、`views/SettingsView.vue` 目标设置页、页面状态检查 |
| D | 罗巧敏 | 26 人工智能 2 班 | 核心开发（兼文案） | 2–3 小时 | `views/StatsView.vue` 历史统计页；协助 PPT 美化、演示视频录制、演讲稿校对 |
| E | 李乐 | 26 人工智能 1 班 | 核心开发 | 1 小时以内 | `views/RegisterView.vue` 注册页（照 `LoginView.vue` 改） |
| F | 陈尔东 | 26 人工智能 1 班 | 测试 / 文案 | 1–2 小时 | 按 `docs/测试用例清单.md` 执行测试并填 `docs/测试报告.md`；`需求说明.md`、`用户手册.md`、答辩 PPT、演讲稿 |

## 开发流程

1. 每件事先开 Issue，再开分支 `feat/xxx` 或 `fix/xxx`；
2. 提交信息格式：`<type>(<scope>): 描述`（feat / fix / docs / test / style / refactor / chore）；
3. 提 PR 并写 `Closes #编号`，CI 全绿 + 1 人 Approve 后合并；
4. `main` 分支受保护，不能直接 push。

详细计划见 [docs/项目计划与分工.md](docs/项目计划与分工.md)。

## 其他文档

- [docs/项目计划与分工.md](docs/项目计划与分工.md)：范围、分工、11 天排期、GitHub 规范
- [docs/开发导读.md](docs/开发导读.md)：代码结构 + 登录流程讲解（新手先看这个）
- [docs/数据库设计.md](docs/数据库设计.md)：三张表字段与关系（陈梓东完善）
- [docs/测试用例清单.md](docs/测试用例清单.md) / [docs/测试报告.md](docs/测试报告.md)
- [docs/需求说明.md](docs/需求说明.md) / [docs/用户手册.md](docs/用户手册.md)（陈尔东）
- [docs/部署记录.md](docs/部署记录.md)：局域网兜底验证 + 正式公网部署记录（地址、启动步骤、在线时间）
- [CHANGELOG.md](CHANGELOG.md)：版本更新日志（v0.1.0 脚手架版 → v1.0.0 期末发布版）

## License

MIT，详见 [LICENSE](LICENSE)。
