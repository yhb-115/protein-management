import hashlib
import os
import sqlite3

# 数据库文件默认放在本脚本旁边；也可以用环境变量 PROTEIN_DB_PATH 指定别的位置（测试时会用到）
DB_PATH = os.getenv("PROTEIN_DB_PATH") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "protein.db"
)

# (名称, 类别, 每100g含蛋白质g) —— 来自 main.py 里的 food_protein 字典
FOODS = [
    # ---- 肉类及禽类 ----
    ("牛肉(瘦)", "肉类及禽类", 20.3),
    ("猪肉(瘦)", "肉类及禽类", 20.3),
    ("羊肉", "肉类及禽类", 20.5),
    ("鸡胸脯肉", "肉类及禽类", 19.4),
    ("鸡腿", "肉类及禽类", 16.4),
    ("鸡肉", "肉类及禽类", 19.3),
    ("鸭肉", "肉类及禽类", 11.1),
    ("牛肉干", "肉类及禽类", 45.6),
    ("猪肝", "肉类及禽类", 20.6),
    # ---- 水产类 ----
    ("草鱼", "水产类", 16.6),
    ("鲤鱼", "水产类", 17.0),
    ("鳕鱼", "水产类", 20.4),
    ("对虾", "水产类", 20.6),
    ("海虾", "水产类", 18.7),
    ("草虾", "水产类", 18.6),
    ("基围虾", "水产类", 18.2),
    ("墨鱼", "水产类", 17.0),
    ("干贝", "水产类", 63.7),
    ("蛤蜊", "水产类", 15.0),
    ("大黄鱼", "水产类", 17.7),
    ("黄鳝", "水产类", 18.0),
    ("鲇鱼", "水产类", 18.3),
    # ---- 蛋类 ----
    ("鸡蛋", "蛋类", 13.3),
    ("松花蛋", "蛋类", 14.2),
    ("鹌鹑蛋", "蛋类", 12.8),
    # ---- 奶类 ----
    ("牛奶", "奶类", 3.0),
    ("酸奶", "奶类", 3.0),
    ("奶酪(干酪)", "奶类", 25.7),
    ("全脂奶粉", "奶类", 24.1),
    # ---- 豆类及制品 ----
    ("黄豆", "豆类及制品", 35.0),
    ("绿豆", "豆类及制品", 21.6),
    ("豇豆", "豆类及制品", 35.1),
    ("豆腐干", "豆类及制品", 12.2),
    ("豆腐", "豆类及制品", 8.1),
    ("豆腐皮", "豆类及制品", 44.6),
    ("腐竹", "豆类及制品", 44.6),
    # ---- 坚果及籽类 ----
    ("花生仁", "坚果及籽类", 24.8),
    ("花生", "坚果及籽类", 21.9),
    ("杏仁", "坚果及籽类", 24.7),
    ("白瓜子", "坚果及籽类", 36.0),
    ("核桃", "坚果及籽类", 14.9),
    ("松子", "坚果及籽类", 14.1),
    ("芝麻", "坚果及籽类", 19.1),
    # ---- 谷物及淀粉 ----
    ("大米(粳米)", "谷物及淀粉", 7.3),
    ("籼米", "谷物及淀粉", 8.2),
    ("小麦粉", "谷物及淀粉", 9.0),
    # ---- 蔬菜类 ----
    ("紫菜(干)", "蔬菜类", 26.7),
    ("蘑菇(干)", "蔬菜类", 21.1),
    ("大白菜", "蔬菜类", 1.5),
    ("香菇", "蔬菜类", 2.7),
    # ---- 水果类 ----
    ("苹果", "水果类", 0.4),
]


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")  # SQLite 默认不检查外键，要手动打开

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            daily_goal    REAL    NOT NULL DEFAULT 60.0,
            created_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        );

        CREATE TABLE IF NOT EXISTS foods (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            name             TEXT    NOT NULL UNIQUE,
            category         TEXT    NOT NULL,
            protein_per_100g REAL    NOT NULL CHECK (protein_per_100g >= 0)
        );

        CREATE TABLE IF NOT EXISTS intake_records (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id     INTEGER NOT NULL,
            food_id     INTEGER NOT NULL,
            weight      REAL    NOT NULL CHECK (weight > 0),
            record_date TEXT    NOT NULL,
            created_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (food_id) REFERENCES foods(id)
        );
    """)

    # 写入食物：INSERT OR IGNORE 表示“已经存在就跳过”，所以脚本可以重复运行
    conn.executemany(
        "INSERT OR IGNORE INTO foods (name, category, protein_per_100g) VALUES (?, ?, ?)",
        FOODS,
    )

    # 放一个演示用户（id=1），方便后面做接口时先不用写登录
    # 密码不明文保存：加盐后做 SHA-256 哈希；演示账号的用户名和密码都是 demo
    salt = "protein-demo-salt"
    demo_hash = hashlib.sha256((salt + "demo").encode("utf-8")).hexdigest()
    conn.execute(
        "INSERT OR IGNORE INTO users (id, username, password_hash, daily_goal) VALUES (1, 'demo', ?, 60.0)",
        (demo_hash,),
    )
    conn.commit()

    food_count = conn.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
    user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    conn.close()
    print(f"建库完成！数据库文件：{DB_PATH}")
    print(f"foods 表共 {food_count} 种食物，users 表共 {user_count} 个用户")


if __name__ == "__main__":
    init_db()