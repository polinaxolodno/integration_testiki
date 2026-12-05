def rating_stars(rating: int, max_rating: int = 5) -> str:
    """Оценка звёздочками: 3 из 5 -> «★★★☆☆».

    Raises:
        ValueError: если оценка вне диапазона.
    """
    if not 0 <= rating <= max_rating:
        raise ValueError(f"rating must be from 0 to {max_rating}")
    stars = '★' * rating
    if rating < max_rating:
        stars += '☆' * (max_rating - rating)
    return stars
