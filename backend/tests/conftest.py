"""pytest 公共配置：每个测试都用一个"临时复制出来的数据库"，不会弄脏真正的 protein.db。"""

import os
import runpy
import sys
from pathlib import Path

import pytest

# 仓库根目录：backend/tests/conftest.py 往上 3 级
ROOT = Path(__file__).resolve().parents[2]
# 让 Python 能找到 backend/app 这个包
sys.path.insert(0, str(ROOT / "backend"))


@pytest.fixture(scope="session")
def client(tmp_path_factory):
    # 1. 在临时目录新建一个数据库文件，并用 init_db.py 初始化
    test_db = tmp_path_factory.mktemp("db") / "protein_test.db"
    os.environ["PROTEIN_DB_PATH"] = str(test_db)
    runpy.run_path(str(ROOT / "database" / "init_db.py"), run_name="__main__")

    # 2. 再导入 app（config.py 会在导入时读取 PROTEIN_DB_PATH 环境变量）
    from fastapi.testclient import TestClient

    from app.main import app

    with TestClient(app) as c:
        yield c