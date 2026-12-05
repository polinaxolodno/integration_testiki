from src.utils.rating import rating_stars


def test_rating_stars() -> None:
    assert rating_stars(3) == '★★★☆☆'
