"""配置文件：集中放"会变的设置"，其他文件都从这里拿。"""

import os
from pathlib import Path

# 仓库根目录：backend/app/config.py → 往上 2 级就是仓库根目录
BASE_DIR = Path(__file__).resolve().parents[2]

# 数据库文件位置：默认是 仓库根目录/database/protein.db，也可以用环境变量 PROTEIN_DB_PATH 覆盖（测试时用）
DATABASE_PATH = Path(os.getenv("PROTEIN_DB_PATH") or (BASE_DIR / "database" / "protein.db"))

# JWT 签名密钥：正式上线前在 backend/.env 里改成别人猜不到的字符串
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me-please-0123456789abcdef")
ALGORITHM = "HS256"
TOKEN_EXPIRE_HOURS = 24 * 7  # 登录 token 有效期：7 天

# 密码加的"盐"，必须和 database/init_db.py 里的保持一致，demo 用户才能登录
PASSWORD_SALT = os.getenv("PASSWORD_SALT", "protein-demo-salt")