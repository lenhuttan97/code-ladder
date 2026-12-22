import pytest

from cart import Cart


def test_new_cart_is_empty():
    assert Cart().total == 0


def test_total_adds_prices():
    cart = Cart()
    cart.add("trà", 30_000)
    cart.add("bánh", 45_000)
    assert cart.total == 75_000


def test_rejects_non_positive_price():
    cart = Cart()
    with pytest.raises(ValueError, match="must be positive, got 0"):
        cart.add("quà", 0)
    assert cart.total == 0


def test_discount():
    cart = Cart()
    cart.add("trà", 0.1)
    cart.add("đá", 0.2)
    assert cart.discounted(0) == pytest.approx(0.3)
