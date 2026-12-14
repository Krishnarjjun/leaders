import pytest
from app import app, students


@pytest.fixture
def client():
    app.config['Testing'] = True
    with app.test_client() as client:
        students.clear()
        yield client

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
