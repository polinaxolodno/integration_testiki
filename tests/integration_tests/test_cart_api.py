from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

URL = "/api/v1/cart/calculate"

class TestCalculateCart():

    def test_ok(self) -> None:
        body = {
            'items' : [
                {'title': 'name', 'price': 10, 'quantity': 1},
                {'title': 'name2', 'price': 10, 'quantity': 2},
            ],
        }
        response = client.post(URL, json=body)
        assert response.status_code == 200
        assert responce.json() == {'subtotal': 30, 'discount': 0, 'delivery': 15, 'total': 45}