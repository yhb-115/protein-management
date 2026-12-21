"""食物库接口：列表 / 关键词搜索 / 分类筛选（组长 A 负责，已写好，也是组员的参考模板）。"""

from fastapi import APIRouter, Depends

from ..db import get_conn
from ..deps import get_current_user

router = APIRouter(prefix="/api/foods", tags=["食物库"])


@router.get("", summary="食物库列表（可按关键词和分类筛选）")
def list_foods(
    keyword: str = "",
    category: str = "",
    user: dict = Depends(get_current_user),
):
    # 用"拼接 SQL + 参数列表"的方式做可选条件；值永远用 ? 占位，防止 SQL 注入
    sql = "SELECT id, name, category, protein_per_100g FROM foods WHERE 1 = 1"
    params: list = []
    if keyword.strip():
        sql += " AND name LIKE ?"
        params.append(f"%{keyword.strip()}%")
    if category.strip():
        sql += " AND category = ?"
        params.append(category.strip())
    sql += " ORDER BY category, id"

    conn = get_conn()
    try:
        rows = conn.execute(sql, params).fetchall()
        categories = [
            r["category"]
            for r in conn.execute("SELECT DISTINCT category FROM foods ORDER BY category").fetchall()
        ]
    finally:
        conn.close()

    return {"total": len(rows), "items": [dict(r) for r in rows], "categories": categories}