"""饮食记录接口：查某天记录、添加一条、删除一条（组长 A 负责，已写好）。"""

import datetime as dt

from fastapi import APIRouter, Depends, HTTPException, Query

from ..db import get_conn
from ..deps import get_current_user
from ..schemas import IntakeIn

router = APIRouter(prefix="/api/intake", tags=["饮食记录"])


@router.get("", summary="查询某天的饮食记录 + 总蛋白质（不传 date 就是今天）")
def list_intake(
    date: str | None = Query(default=None, description="日期 YYYY-MM-DD"),
    user: dict = Depends(get_current_user),
):
    record_date = date or dt.date.today().isoformat()
    try:
        dt.date.fromisoformat(record_date)
    except ValueError:
        raise HTTPException(status_code=400, detail="日期格式不对，应该像 2026-12-21 这样")

    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT r.id, r.food_id, f.name AS food_name, f.category, f.protein_per_100g,
                   r.weight,
                   ROUND(r.weight * f.protein_per_100g / 100.0, 2) AS protein,
                   r.record_date, r.created_at
            FROM intake_records r
            JOIN foods f ON f.id = r.food_id
            WHERE r.user_id = ? AND r.record_date = ?
            ORDER BY r.id DESC
            """,
            (user["id"], record_date),
        ).fetchall()
    finally:
        conn.close()

    items = [dict(r) for r in rows]
    total = round(sum(item["protein"] for item in items), 2)
    goal = user["daily_goal"]
    percent = round(min(total / goal * 100, 100), 1) if goal > 0 else 0.0
    return {
        "date": record_date,
        "items": items,
        "total_protein": total,
        "daily_goal": goal,
        "percent": percent,
    }


@router.post("", status_code=201, summary="添加一条饮食记录（蛋白质由后端现算，不存表）")
def add_intake(body: IntakeIn, user: dict = Depends(get_current_user)):
    record_date = body.record_date.isoformat() if body.record_date else dt.date.today().isoformat()

    conn = get_conn()
    try:
        # 1. 先确认食物存在（外键要求 food_id 必须在 foods 表里）
        food = conn.execute(
            "SELECT id, name, protein_per_100g FROM foods WHERE id = ?", (body.food_id,)
        ).fetchone()
        if food is None:
            raise HTTPException(status_code=404, detail="食物不存在，请检查 food_id")

        # 2. 插入记录，user_id 一律用 token 里的当前用户，不信前端传来的
        cur = conn.execute(
            "INSERT INTO intake_records (user_id, food_id, weight, record_date) VALUES (?, ?, ?, ?)",
            (user["id"], body.food_id, body.weight, record_date),
        )
        conn.commit()
        new_id = cur.lastrowid
    finally:
        conn.close()

    protein = round(body.weight * food["protein_per_100g"] / 100.0, 2)
    return {
        "id": new_id,
        "food_id": body.food_id,
        "food_name": food["name"],
        "weight": body.weight,
        "protein": protein,
        "record_date": record_date,
    }


@router.delete("/{record_id}", summary="删除一条饮食记录（只能删自己的）")
def delete_intake(record_id: int, user: dict = Depends(get_current_user)):
    conn = get_conn()
    try:
        # 关键：WHERE 里同时判断 id 和 user_id，别人的记录查不到 → 404，防止越权删除
        row = conn.execute(
            "SELECT id FROM intake_records WHERE id = ? AND user_id = ?",
            (record_id, user["id"]),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="记录不存在，或者这条记录不是你的")

        conn.execute("DELETE FROM intake_records WHERE id = ?", (record_id,))
        conn.commit()
    finally:
        conn.close()

    return {"message": "删除成功", "id": record_id}