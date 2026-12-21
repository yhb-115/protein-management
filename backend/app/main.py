"""后端入口：uvicorn app.main:app --reload
启动后打开 http://127.0.0.1:8000/docs 就能看到所有接口并在线测试。
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .config import BASE_DIR
from .db import ensure_database
from .routers import auth, foods, intake, stats, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 服务启动时：如果 database/protein.db 不存在，自动建库
    ensure_database()
    yield


app = FastAPI(
    title="蛋白质管理系统 API",
    version="1.0.0",
    description="2026 级人工智能一班小组项目：食物库、今日饮食记录、目标进度、历史统计。",
    lifespan=lifespan,
)

# 跨域：开发时前端在 5173 端口、后端在 8000 端口，允许前端请求后端
# （用 Bearer token 鉴权不靠 cookie，所以 allow_credentials=False 即可）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册各模块的路由
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(foods.router)
app.include_router(intake.router)
app.include_router(stats.router)


@app.get("/api/health", tags=["系统"], summary="健康检查")
def health():
    return {"status": "ok"}


# ---- 如果前端已经打包好（frontend/dist 存在），后端顺便把网页也一起提供 ----
# 这样部署时只需要启动后端一个服务：http://服务器IP:8000 直接打开网页
FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
if FRONTEND_DIST.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def spa_fallback(full_path: str):
        # 不存在的 /api/xxx 仍然按接口 404 处理
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="接口不存在")
        file = FRONTEND_DIST / full_path
        if full_path and file.is_file():
            return FileResponse(file)
        # 其他路径一律返回 index.html，交给前端路由（Vue Router）处理
        return FileResponse(FRONTEND_DIST / "index.html")