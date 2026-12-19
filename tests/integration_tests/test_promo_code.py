import json

from fastapi.testclient import TestClient

from src.main import app
from src.route.shop.promo_code import get_promo_code

client = TestClient(app)
URL = '/api/v1/promo-code/get/{code}'

def test_lower_promo_code() -> None:
    body = 'dragon25'
    response = client.get(f"/api/v1/promo-code/get/{body}")
    assert response.status_code == 404
    assert response.json() == {"detail": f"Promo code {body} not found"}