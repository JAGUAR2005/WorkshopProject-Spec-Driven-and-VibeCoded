import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_index():
    response = client.get("/")
    assert response.status_code == 200
    assert "QR Generator" in response.text

def test_generate_qr():
    response = client.get("/generate?name=TestName")
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/png"
    # Basic check that we got some data
    assert len(response.content) > 100

def test_generate_qr_no_name():
    # FastAPI will return 422 if the query param is missing (if we defined it as required)
    # In our main.py, name: str is required by FastAPI
    response = client.get("/generate")
    assert response.status_code == 422
