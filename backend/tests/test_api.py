"""接口测试：python -m pytest（在 backend 目录下运行）
每个 test_ 函数就是一条"自动检查"，全绿表示接口都按约定工作。
"""

import uuid

import pytest


def register_and_login(client, username="tester", password="1234"):
    """小工具：注册并登录一个测试用户，返回带 token 的请求头。"""
    client.post("/api/auth/register", json={"username": username, "password": password})
    res = client.post("/api/auth/login", json={"username": username, "password": password})
    assert res.status_code == 200
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_health(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_register_success_then_login(client):
    username = "u_" + uuid.uuid4().hex[:8]
    res = client.post("/api/auth/register", json={"username": username, "password": "abcd"})
    assert res.status_code == 201
    assert res.json()["username"] == username

    res = client.post("/api/auth/login", json={"username": username, "password": "abcd"})
    assert res.status_code == 200
    data = res.json()
    assert data["access_token"]
    assert data["user"]["username"] == username
    assert data["user"]["daily_goal"] == 60.0


def test_register_duplicate_username(client):
    res = client.post("/api/auth/register", json={"username": "demo", "password": "abcd"})
    assert res.status_code == 400


def test_register_invalid_body(client):
    res = client.post("/api/auth/register", json={"username": "x", "password": "abcd"})
    assert res.status_code == 422  # 用户名太短


def test_login_wrong_password(client):
    res = client.post("/api/auth/login", json={"username": "demo", "password": "wrong"})
    assert res.status_code == 401


def test_me_without_token(client):
    res = client.get("/api/users/me")
    assert res.status_code == 401


def test_demo_user_can_login(client):
    res = client.post("/api/auth/login", json={"username": "demo", "password": "demo"})
    assert res.status_code == 200
    headers = {"Authorization": f"Bearer {res.json()['access_token']}"}
    me = client.get("/api/users/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["username"] == "demo"


def test_foods_list(client):
    headers = register_and_login(client, "food_" + uuid.uuid4().hex[:8])
    res = client.get("/api/foods", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 51
    assert "水产类" in data["categories"]


def test_foods_search_and_filter(client):
    headers = register_and_login(client, "food2_" + uuid.uuid4().hex[:8])
    res = client.get("/api/foods", params={"keyword": "羊肉"}, headers=headers)
    assert [item["name"] for item in res.json()["items"]] == ["羊肉"]

    res = client.get("/api/foods", params={"category": "水产类"}, headers=headers)
    assert res.json()["total"] == 13


def test_intake_add_list_delete(client):
    headers = register_and_login(client, "intake_" + uuid.uuid4().hex[:8])
    day = "2026-12-20"

    # 一开始这天是空的
    res = client.get("/api/intake", params={"date": day}, headers=headers)
    assert res.json()["total_protein"] == 0.0

    # 添加 200g 羊肉（food_id=3，每 100g 含 20.5g 蛋白质 → 41.0g）
    res = client.post("/api/intake", json={"food_id": 3, "weight": 200, "record_date": day}, headers=headers)
    assert res.status_code == 201
    assert res.json()["protein"] == 41.0
    record_id = res.json()["id"]

    # 再查：总量 41.0，进度 41/60 = 68.3%
    data = client.get("/api/intake", params={"date": day}, headers=headers).json()
    assert data["total_protein"] == 41.0
    assert data["percent"] == 68.3
    assert len(data["items"]) == 1

    # 删除后归零
    res = client.delete(f"/api/intake/{record_id}", headers=headers)
    assert res.status_code == 200
    data = client.get("/api/intake", params={"date": day}, headers=headers).json()
    assert data["total_protein"] == 0.0


def test_intake_invalid_input(client):
    headers = register_and_login(client, "bad_" + uuid.uuid4().hex[:8])
    res = client.post("/api/intake", json={"food_id": 3, "weight": -5}, headers=headers)
    assert res.status_code == 422  # 克数不能是负数
    res = client.post("/api/intake", json={"food_id": 99999, "weight": 100}, headers=headers)
    assert res.status_code == 404  # 食物不存在


def test_cannot_delete_others_record(client):
    headers_a = register_and_login(client, "usera_" + uuid.uuid4().hex[:8])
    headers_b = register_and_login(client, "userb_" + uuid.uuid4().hex[:8])
    res = client.post("/api/intake", json={"food_id": 3, "weight": 100, "record_date": "2026-12-19"}, headers=headers_a)
    record_id = res.json()["id"]

    # B 想删 A 的记录 → 404
    res = client.delete(f"/api/intake/{record_id}", headers=headers_b)
    assert res.status_code == 404
    # A 自己删 → 200
    res = client.delete(f"/api/intake/{record_id}", headers=headers_a)
    assert res.status_code == 200


# ---- 下面两个接口由陈梓东负责实现，实现好以后 pytest 会显示 XPASS（表示已通过），把 xfail 那一行删掉即可 ----
@pytest.mark.xfail(reason="陈梓东待实现：PUT /api/users/me/goal（Issue #08）", strict=False)
def test_update_goal(client):
    headers = register_and_login(client, "goal_" + uuid.uuid4().hex[:8])
    res = client.put("/api/users/me/goal", json={"daily_goal": 80}, headers=headers)
    assert res.status_code == 200
    assert client.get("/api/users/me", headers=headers).json()["daily_goal"] == 80.0


@pytest.mark.xfail(reason="陈梓东待实现：GET /api/stats/weekly（Issue #09）", strict=False)
def test_weekly_stats(client):
    headers = register_and_login(client, "stat_" + uuid.uuid4().hex[:8])
    res = client.get("/api/stats/weekly", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert len(data["items"]) == 7
    assert all("date" in item and "total_protein" in item for item in data["items"])