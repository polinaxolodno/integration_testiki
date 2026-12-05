import pytest

from src.utils.inventory import split_into_stacks


@pytest.mark.parametrize(('quantity', 'stack_size', 'expected'), [
    (45, 20, [20, 20, 5]),
    (40, 20, [20, 20]),
    (3, 20, [3]),
    (0, 20, []),
    (5, 1, [1, 1, 1, 1, 1]),
], ids=['with-rest', 'exact', 'less-than-stack', 'empty', 'stack-of-one'])
def test_split_into_stacks(quantity: int, stack_size: int, expected: list[int]) -> None:
    assert split_into_stacks(quantity, stack_size) == expected


def test_split_into_stacks_default_size() -> None:
    assert split_into_stacks(25) == [20, 5]


def test_split_into_stacks_negative_quantity() -> None:
    with pytest.raises(ValueError, match="quantity can't be negative"):
        split_into_stacks(-1)
