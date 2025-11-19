import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_index_renders(client):
    resp = client.get("/")
    assert resp.status_code == 200
    # on vérifie que la salutation attendue est dans le HTML
    assert b"Hello, World!" in resp.data
