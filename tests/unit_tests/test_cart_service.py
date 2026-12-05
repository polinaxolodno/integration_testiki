import pytest

from src.exception.common import BadRequestException
from src.schema.shop.cart import CartInput, CartItemInput
from src.service.shop.cart import CartService


def make_cart(*prices: int, promo_code: str | None = None) -> CartInput:
    """Корзина, в которой каждого товара по одной штуке."""
    items = [CartItemInput(title=f'Товар {i}', price=price, quantity=1) for i, price in enumerate(prices)]
    return CartInput(items=items, promo_code=promo_code)


class TestCartService:
    """Расчёт корзины: сумма, скидка, доставка."""

    def test_subtotal_counts_quantity(self) -> None:
        cart = CartInput(items=[
            CartItemInput(title='Зелье здоровья', price=25, quantity=3),
            CartItemInput(title='Карта подземелья', price=5, quantity=1),
        ])
        assert CartService.calculate(cart).subtotal == 80

    def test_delivery_is_paid_for_small_cart(self) -> None:
        result = CartService.calculate(make_cart(40))
        assert result.delivery == 15
        assert result.total == 55

    def test_delivery_is_free_from_100(self) -> None:
        result = CartService.calculate(make_cart(60, 40))
        assert result.delivery == 0
        assert result.total == 100

    def test_promo_code(self) -> None:
        result = CartService.calculate(make_cart(200, promo_code='HERO10'))
        assert (result.subtotal, result.discount, result.delivery, result.total) == (200, 20, 0, 180)

    def test_unknown_promo_code(self) -> None:
        with pytest.raises(BadRequestException) as exc_info:
            CartService.calculate(make_cart(200, promo_code='FREE100'))
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == 'Unknown promo code: FREE100'
