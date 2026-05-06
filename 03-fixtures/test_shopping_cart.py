from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from shopping_cart import Cart


# A FIXTURE is reusable setup code. The @pytest.fixture decorator turns
# this function into something tests can ask for by listing its name as
# a parameter (see the tests below).
@pytest.fixture
def cart_with_two_items():
    cart = Cart()
    cart.add("apple", 1.00)
    cart.add("bread", 3.50)
    return cart


# The parameter name `cart_with_two_items` MUST match the fixture name
# above. pytest sees the match, runs the fixture, and passes the result in.
def test_total_sums_prices(cart_with_two_items):
    result = cart_with_two_items.total()
    assert result == 4.50, f"expected 4.50, got {result}"


# Each test gets its OWN fresh cart — removing here doesn't affect the
# other tests. That's the whole point of fixtures over a global variable.
def test_remove_takes_item_out(cart_with_two_items):
    cart_with_two_items.remove("apple")
    result = cart_with_two_items.total()
    assert result == 3.50, f"expected 3.50, got {result}"


def test_apply_discount(cart_with_two_items):
    # 4.50 * (1 - 10/100) = 4.05
    result = cart_with_two_items.apply_discount(10)
    assert result == 4.05, f"expected 4.05, got {result}"
