from fastapi.testclient import TestClient
from src.config import APP_VERSION
from src.route.general_info.app_info import get_app_info
from src.main import app

client = TestClient(app)

URL = '/api/v1/app-info/versions'

def test_app_version() -> None:
    response = client.get(URL)
    assert response.status_code == 200
    assert response.json() == {"back_version": APP_VERSION}