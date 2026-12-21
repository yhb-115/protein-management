"""公共依赖：get_current_user —— 从请求头里的 token 认出"当前登录的是谁"。"""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from .db import get_conn
from .security import decode_token

# HTTPBearer 负责从请求头 Authorization: Bearer xxx 里把 xxx 取出来
bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    """任何需要登录的接口，参数里写 user = Depends(get_current_user) 就能拿到当前用户。
    没带 token / token 过期 / token 是假的 / 用户不存在 → 一律返回 401。
    """
    if credentials is None:
        raise HTTPException(status_code=401, detail="请先登录")

    user_id = decode_token(credentials.credentials)
    if user_id is None:
        raise HTTPException(status_code=401, detail="登录已失效，请重新登录")

    conn = get_conn()
    try:
        row = conn.execute(
            "SELECT id, username, daily_goal, created_at FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()
    finally:
        conn.close()

    if row is None:
        raise HTTPException(status_code=401, detail="用户不存在，请重新登录")
    return dict(row)