"""统计接口：最近 7 天每天摄入量 —— 陈梓东负责（Issue #09）。"""

from fastapi import APIRouter, Depends, HTTPException

from ..deps import get_current_user

router = APIRouter(prefix="/api/stats", tags=["统计"])


# ============================================================================
# TODO(陈梓东)：实现"最近 7 天统计"接口 —— Issue #09
# ----------------------------------------------------------------------------
# 目标：传入 end（截止日期，不传就是今天），返回从 end 往前数 7 天，每天的总蛋白质。
# 返回格式：
#   {"items": [{"date": "2026-12-15", "total_protein": 0.0}, ...共 7 条, 从早到晚],
#    "goal": user["daily_goal"]}
#
# 提示 1：算日期（Python 自带 datetime 库）
#   import datetime as dt
#   end_day = dt.date.fromisoformat(end) if end else dt.date.today()
#   days = [(end_day - dt.timedelta(days=i)).isoformat() for i in range(6, -1, -1)]  # 从早到晚 7 天
#
# 提示 2：查数据库（GROUP BY 按日期分员求和）
#   SELECT r.record_date, ROUND(SUM(r.weight * f.protein_per_100g / 100.0), 2) AS total
#   FROM intake_records r
#   JOIN foods f ON f.id = r.food_id
#   WHERE r.user_id = ? AND r.record_date BETWEEN ? AND ?
#   GROUP BY r.record_date
#   参数：(user["id"], days[0], days[-1])
#
# 提示 3：把查询结果变成 {日期: 总量} 的字典，再按 days 逐天取，没有记录的日期补 0.0
#   totals = {row["record_date"]: row["total"] for row in rows}
#   items = [{"date": d, "total_protein": totals.get(d, 0.0)} for d in days]
#
# 照 foods.py 里 get_conn() / conn.execute(sql, params).fetchall() / finally: conn.close() 的写法改。
# ============================================================================
@router.get("/weekly", summary="最近 7 天每天的蛋白质摄入总量（陈梓东负责，见 Issue #09）")
def weekly_stats(end: str | None = None, user: dict = Depends(get_current_user)):
    raise HTTPException(status_code=501, detail="该接口由陈梓东负责实现（见 Issue #09）")