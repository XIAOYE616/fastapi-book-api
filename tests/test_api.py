import os
from pathlib import Path

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./test_books.db"

from fastapi.testclient import TestClient

from app.main import app


def teardown_module() -> None:
    Path("test_books.db").unlink(missing_ok=True)


def test_book_crud() -> None:
    with TestClient(app) as client:
        created = client.post(
            "/books",
            json={
                "name": "FastAPI 实战",
                "author": "测试作者",
                "price": 59.9,
                "publisher": "测试出版社",
            },
        )
        assert created.status_code == 201
        book_id = created.json()["id"]

        listed = client.get("/books", params={"name": "FastAPI"})
        assert listed.status_code == 200
        assert listed.json()["total"] == 1

        updated = client.patch(f"/books/{book_id}", json={"price": 69.9})
        assert updated.status_code == 200
        assert updated.json()["price"] == 69.9

        deleted = client.delete(f"/books/{book_id}")
        assert deleted.status_code == 204

        missing = client.get(f"/books/{book_id}")
        assert missing.status_code == 404

