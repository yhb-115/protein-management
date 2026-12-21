"""统计接口：最近 7 天每天摄入量（陈梓东，Issue #09）。"""

import datetime as dt

from fastapi import APIRouter, Depends

from ..db import get_conn
from ..deps import get_current_user

router = APIRouter(prefix="/api/stats", tags=["统计"])


@router.get("/weekly", summary="最近 7 天每天的蛋白质摄入总量")
def weekly_stats(end: str | None = None, user: dict = Depends(get_current_user)):
    # 1. 算日期：end 不传就是今天；days 是从早到晚 7 个日期字符串
    end_day = dt.date.fromisoformat(end) if end else dt.date.today()
    days = [(end_day - dt.timedelta(days=i)).isoformat() for i in range(6, -1, -1)]

    # 2. 查数据库：按日期分组，把每天所有记录的蛋白质加起来
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT r.record_date, ROUND(SUM(r.weight * f.protein_per_100g / 100.0), 2) AS total
            FROM intake_records r
            JOIN foods f ON f.id = r.food_id
            WHERE r.user_id = ? AND r.record_date BETWEEN ? AND ?
            GROUP BY r.record_date
            """,
            (user["id"], days[0], days[-1]),
        ).fetchall()
    finally:
        conn.close()

    # 3. 查出来的行变成 {日期: 总量}，没有记录的日期补 0.0
    totals = {row["record_date"]: row["total"] for row in rows}
    items = [{"date": d, "total_protein": totals.get(d, 0.0)} for d in days]
    return {"items": items, "goal": user["daily_goal"]}
