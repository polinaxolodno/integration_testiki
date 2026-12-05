def coins_word(amount: int) -> str:
    """Слово «монета» в нужной форме: 1 монета, 2 монеты, 5 монет, 11 монет."""
    if amount % 100 in (11, 12, 13, 14):
        return 'монет'
    last_digit = amount % 10
    if last_digit == 1:
        return 'монета'
    if last_digit in (2, 3, 4):
        return 'монеты'
    return 'монет'
