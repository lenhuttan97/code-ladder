def apply_discount(price, percent):
    return price - percent


def test_ten_percent():
    assert apply_discount(200, 10) == 180


def test_order():
    order = {"customer": "Lan", "items": ["trà", "bánh"]}
    assert order == {"customer": "Lan", "items": ["trà", "sữa"]}
