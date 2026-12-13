import pytest
import main
from fastapi.testclient import TestClient

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def reset_store():
    main._items_db.clear()
    yield
    main._items_db.clear()


def test_list_empty():
    response = client.get("/list")
    assert response.status_code == 200
    assert response.json() == []


def test_list_returns_created_items():
    item = {"name": "Widget", "price": 9.99}
    client.post("/items", json=item)

    response = client.get("/list")
    assert response.status_code == 200
    assert response.json() == [item]


def test_list_pagination():
    items = [
        {"name": "Widget", "price": 9.99},
        {"name": "Gadget", "price": 19.99},
        {"name": "Gizmo", "price": 29.99},
    ]
    for item in items:
        client.post("/items", json=item)

    response = client.get("/list", params={"skip": 1, "limit": 1})
    assert response.status_code == 200
    assert response.json() == [items[1]]


def test_list_invalid_pagination_params():
    response = client.get("/list", params={"skip": -1})
    assert response.status_code == 422


def test_all_lists_empty():
    response = client.get("/all-lists")
    assert response.status_code == 200
    assert response.json() == []


def test_all_lists_returns_all_items():
    items = [
        {"name": "Widget", "price": 9.99},
        {"name": "Gadget", "price": 19.99},
        {"name": "Gizmo", "price": 29.99},
    ]
    for item in items:
        client.post("/items", json=item)

    response = client.get("/all-lists")
    assert response.status_code == 200
    assert response.json() == items
