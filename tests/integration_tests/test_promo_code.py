import json

from fastapi.testclient import TestClient

from src.main import app
from src.route.shop.promo_code import get_promo_code

client = TestClient(app)
URL = '/api/v1/promo-code/get/{code}'

def test_lower_promo_code() -> None:
    body = {'promo_code':'dragon25'}
    response = client.get(URL)
    assert response.status_code == 404
    assert response.json() == {"detail": "Promo code {'dragon25'} not found"}