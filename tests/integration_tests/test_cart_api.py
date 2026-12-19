from urllib import response

from _pytest import mark
from fastapi.testclient import TestClient
import pytest
from src.const.promo_code import PROMO_CODES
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
        assert response.json() == {'subtotal': 30, 'discount': 0, 'delivery': 15, 'total': 45}

    def test_bad_request(self) -> None:
        body = {
            'items' : [
                {'title': 'potion', 'price': 25, 'quantity': 3},
                {'title': 'card', 'price': 5, 'quantity': 1},
            ],
            'promo_code' : 'FREE100'
        }
        response = client.post(URL, json=body)
        assert response.status_code == 400
        assert response.json() == {'detail': 'Unknown promo code: FREE100'}

    def test_promocode(self) -> None:
        body = {
            'items' : [
                {'title': 'name', 'price': 10, 'quantity': 1},
            ],
            'promo_code' : 'dragon25'
        }
        response = client.post(URL, json=body)
        assert response.status_code == 422

    # @pytest.mark.parametrize(('body', 'loc', 'error_type'), [
    #     ((99, 'dragon25', (422)),
    #     (100, None, (100, 0, 0, 100)),
    #     (101, None, (101, 0, 0, 101)),
    # ])