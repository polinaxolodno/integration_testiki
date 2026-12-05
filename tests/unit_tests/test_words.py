import pytest

from src.utils.words import coins_word


@pytest.mark.parametrize(('amount', 'expected'), [
    (1, 'монета'), (21, 'монета'),
    (2, 'монеты'), (22, 'монеты'),
    (5, 'монет'), (11, 'монет'), (111, 'монет'),
], ids=['1', '21', '2', '22', '5', '11', '111'])
def test_coins_word(amount: int, expected: str) -> None:
    assert coins_word(amount) == expected
