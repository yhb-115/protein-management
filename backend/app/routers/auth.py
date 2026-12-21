"""认证接口：注册、登录（组长 A 负责，已写好）。"""

import sqlite3

from fastapi import APIRouter, HTTPException

from ..db import get_conn
from ..schemas import LoginIn, RegisterIn
from ..security import create_token, hash_password, verify_password

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/register", status_code=201, summary="注册新用户")
def register(body: RegisterIn):
    conn = get_conn()
    try:
        # 1. 先查重名
        exists = conn.execute(
            "SELECT id FROM users WHERE username = ?", (body.username,)
        ).fetchone()
        if exists is not None:
            raise HTTPException(status_code=400, detail="用户名已存在")

        # 2. 密码哈希后存库（不存明文）
        cur = conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (body.username, hash_password(body.password)),
        )
        conn.commit()
        user_id = cur.lastrowid
    except sqlite3.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=400, detail="用户名已存在")
    finally:
        conn.close()

    return {"id": user_id, "username": body.username, "daily_goal": 60.0, "message": "注册成功"}


@router.post("/login", summary="登录，返回 token")
def login(body: LoginIn):
    conn = get_conn()
    try:
        row = conn.execute(
            "SELECT id, username, password_hash, daily_goal FROM users WHERE username = ?",
            (body.username.strip(),),
        ).fetchone()
    finally:
        conn.close()

    # 用户不存在 或 密码不对 → 都返回同一句话，避免别人猜出哪些用户名存在
    if row is None or not verify_password(body.password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="用户名或密码错误")

    token = create_token(row["id"])
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"id": row["id"], "username": row["username"], "daily_goal": row["daily_goal"]},
    }