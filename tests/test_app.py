
import pytest
from app import app, init_db


@pytest.fixture
def client(tmp_path):
    test_database = tmp_path / "test.db"

    app.config.update(
        TESTING=True,
        DATABASE=str(test_database)
    )

    with app.app_context():
        init_db()

    with app.test_client() as client:
        yield client


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_add_content(client):
    response = client.post("/add", data={
        "title": "Test İçeriği",
        "platform": "Instagram",
        "publish_date": "2026-12-28",
        "description": "Otomatik test açıklaması"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert "Test İçeriği" in response.get_data(as_text=True)


def test_edit_content(client):
    client.post("/add", data={
        "title": "Eski Başlık",
        "platform": "Instagram",
        "publish_date": "2026-12-28",
        "description": "Eski açıklama"
    })

    response = client.post("/edit/1", data={
        "title": "Güncellenmiş Başlık",
        "platform": "Instagram",
        "publish_date": "2026-12-29",
        "description": "Yeni açıklama",
        "status": "Planlandı"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert "Güncellenmiş Başlık" in response.get_data(as_text=True)
    assert "Planlandı" in response.get_data(as_text=True)


def test_delete_content(client):
    client.post("/add", data={
        "title": "Silinecek İçerik",
        "platform": "Instagram",
        "publish_date": "2026-12-28",
        "description": "Silme testi"
    })

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert "Silinecek İçerik" not in response.get_data(as_text=True)
