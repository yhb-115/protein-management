"""用户接口：查看当前用户（A 已写好）、修改每日目标（陈梓东负责）。"""

from fastapi import APIRouter, Depends, HTTPException

from ..deps import get_current_user
from ..db import get_conn
from ..schemas import GoalIn

router = APIRouter(prefix="/api/users", tags=["用户"])


@router.get("/me", summary="当前登录用户的信息")
def read_me(user: dict = Depends(get_current_user)):
    return user


# ============================================================================
# TODO(陈梓东)：实现"修改每日目标"接口 —— Issue #08
# ----------------------------------------------------------------------------
# 步骤（照着 auth.py 里 register 的写法改）：
#   1. conn = get_conn()
#   2. conn.execute("UPDATE users SET daily_goal = ? WHERE id = ?", (body.daily_goal, user["id"]))
#   3. conn.commit()
#   4. conn.close()  （放在 finally 里更稳）
#   5. 返回：{"id": user["id"], "username": user["username"], "daily_goal": body.daily_goal}
#
# 写完怎么测：启动后端 → 打开 http://127.0.0.1:8000/docs →
#   先调 POST /api/auth/login 拿到 access_token → 点右上角 Authorize 把 token 填进去 →
#   调 PUT /api/users/me/goal 传 {"daily_goal": 80} → 再调 GET /api/users/me 看看变没变。
# ============================================================================
@router.put("/me/goal", summary="修改每日蛋白质目标（陈梓东负责，见 Issue #08）")
def update_goal(body: GoalIn, user: dict = Depends(get_current_user)):
    conn = get_conn()
    try:
        conn.execute(
            "UPDATE users SET daily_goal = ? WHERE id = ?",
            (body.daily_goal, user["id"]),
        )
        conn.commit()
    finally:
        conn.close()
    return {"id": user["id"], "username": user["username"], "daily_goal": body.daily_goal}
