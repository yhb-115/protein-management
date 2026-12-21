"""数据库小工具：所有接口要连数据库，都调用这里的 get_conn()。"""

import runpy
import sqlite3
from pathlib import Path

from .config import BASE_DIR, DATABASE_PATH


def get_conn() -> sqlite3.Connection:
    """打开数据库连接。
    - row_factory = sqlite3.Row：查出来的每一行可以像字典一样用列名取值，比如 row["name"]
    - PRAGMA foreign_keys = ON：打开外键检查（SQLite 默认是关的）
    """
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def ensure_database() -> None:
    """如果 protein.db 不存在，就自动运行 database/init_db.py 建库（方便新电脑一键启动）。"""
    if DATABASE_PATH.exists():
        return
    init_script = Path(BASE_DIR) / "database" / "init_db.py"
    runpy.run_path(str(init_script), run_name="__main__")