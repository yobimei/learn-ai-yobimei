import requests

BASE_URL = "http://127.0.0.1:8000"


def test_create_todo():
    payload = {
        "title": "自动化测试新增",
        "description": "通过 test_api.py 创建",
        "tags": ["测试", "自动化"]
    }

    response = requests.post(f"{BASE_URL}/api/todos", json=payload)
    assert response.status_code == 200, response.text

    data = response.json()
    assert data["code"] == 0
    assert data["msg"] == "创建成功"
    assert data["data"]["title"] == payload["title"]

    todo_id = data["data"]["id"]
    print(f"新增成功，ID：{todo_id}")
    return todo_id


def test_search_todos():
    response = requests.get(
        f"{BASE_URL}/api/todos/search",
        params={"page": 1, "size": 10}
    )

    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0
    assert "total" in data["data"]
    assert "items" in data["data"] or "list" in data["data"]

    print(f"查询成功，总数：{data['data']['total']}")


def test_search_by_keyword(keyword):
    response = requests.get(
        f"{BASE_URL}/api/todos/search",
        params={"page": 1, "size": 10, "keyword": keyword}
    )

    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0

    print(f"关键词搜索“{keyword}”成功")


def test_filter_by_status():
    response = requests.get(
        f"{BASE_URL}/api/todos/search",
        params={"page": 1, "size": 10, "status": "pending"}
    )

    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0

    print("按状态筛选成功")


def test_get_todo_by_id(todo_id):
    response = requests.get(f"{BASE_URL}/api/todos/{todo_id}")

    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0
    assert data["data"]["id"] == todo_id

    print(f"根据 ID 查询成功，ID：{todo_id}")


def test_mark_complete(todo_id):
    response = requests.patch(f"{BASE_URL}/api/todos/{todo_id}/complete")
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0
    assert data["data"]["completed"] is True
    print(f"标记完成成功")


def test_mark_pending(todo_id):
    response = requests.patch(f"{BASE_URL}/api/todos/{todo_id}/pending")
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0
    assert data["data"]["completed"] is False
    print(f"标记未完成成功")


def test_delete_todo(todo_id):
    response = requests.delete(f"{BASE_URL}/api/todos/{todo_id}")

    assert response.status_code == 200, response.text
    data = response.json()
    assert data["code"] == 0

    print(f"删除成功，ID：{todo_id}")


def test_deleted_todo_not_found(todo_id):
    response = requests.get(f"{BASE_URL}/api/todos/{todo_id}")
    assert response.status_code == 404 or response.json().get("code") != 0
    print("删除后查询不到，符合预期")


if __name__ == "__main__":
    print("开始执行 TODO API 测试...\n")

    todo_id = test_create_todo()
    test_search_todos()
    test_search_by_keyword("自动化测试")
    test_filter_by_status()
    test_get_todo_by_id(todo_id)
    test_mark_complete(todo_id)
    test_mark_pending(todo_id)
    test_delete_todo(todo_id)
    test_deleted_todo_not_found(todo_id)

    print("\n全部接口测试通过！")
