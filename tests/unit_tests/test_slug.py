from src.utils.slug import slugify


def test_slugify() -> None:
    assert slugify('Деревянный меч') == 'derevyannyy-mech'


def test_slugify_removes_punctuation() -> None:
    assert slugify('Ёжик в тумане!') == 'ezhik-v-tumane'
    assert slugify('  Щит  — чародея ') == 'schit-charodeya'
