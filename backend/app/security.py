"""安全相关：密码加密、生成和校验登录 token（JWT）。"""

import hashlib
from datetime import datetime, timedelta, timezone

import jwt

from .config import ALGORITHM, PASSWORD_SALT, SECRET_KEY, TOKEN_EXPIRE_HOURS


def hash_password(password: str) -> str:
    """把明文密码变成一串哈希值（不可逆），和 init_db.py 的写法一致。"""
    return hashlib.sha256((PASSWORD_SALT + password).encode("utf-8")).hexdigest()


def verify_password(password: str, password_hash: str) -> bool:
    """校验用户输入的密码和数据库里存的哈希值是否匹配。"""
    return hash_password(password) == password_hash


def create_token(user_id: int) -> str:
    """登录成功后，给这个用户发一张"电子门票"（JWT）。
    payload 里存了：sub=用户 id，exp=过期时间。
    """
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(hours=TOKEN_EXPIRE_HOURS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> int | None:
    """校验门票真假和是否过期：有效就返回 user_id，无效返回 None。"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None