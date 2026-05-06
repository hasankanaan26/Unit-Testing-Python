# 03 — Fixtures

## The pain

Imagine three tests for a shopping cart, each needing the same starting state — a cart with a couple of items in it. Without any tricks, you'd write:

```python
def test_total_sums_prices():
    cart = Cart()
    cart.add("apple", 1.00)
    cart.add("bread", 3.50)
    assert cart.total() == 4.50

def test_remove_takes_item_out():
    cart = Cart()
    cart.add("apple", 1.00)
    cart.add("bread", 3.50)
    cart.remove("apple")
    assert cart.total() == 3.50

def test_apply_discount():
    cart = Cart()
    cart.add("apple", 1.00)
    cart.add("bread", 3.50)
    assert cart.apply_discount(10) == 4.05
```

Three lines of identical setup, copy-pasted into every test. Annoying — and if you change the `Cart` API later, you have to update three places.

## The fix: fixtures

A **fixture** is a piece of setup code that pytest runs for you, automatically, whenever a test asks for it. You write the setup once, and tests that want it just list it as a parameter.

Here's the same setup as a fixture:

```python
import pytest

@pytest.fixture
def cart_with_two_items():
    cart = Cart()
    cart.add("apple", 1.00)
    cart.add("bread", 3.50)
    return cart
```

Now any test can ask for it by adding the fixture name as a parameter:

```python
def test_total_sums_prices(cart_with_two_items):
    assert cart_with_two_items.total() == 4.50
```

That's the whole trick. The parameter name **must match the fixture function name**. pytest sees the parameter, finds the matching fixture, runs it, and passes whatever the fixture returns into the test.

## Each test gets its own fresh copy

This matters: every test that asks for `cart_with_two_items` gets a **brand-new cart**. If one test removes an item, the next test still starts with two items. Tests don't pollute each other — that's the whole point of fixtures over a shared global variable.

## See it work

[test_shopping_cart.py](test_shopping_cart.py) has three tests, all sharing one fixture. Compare it to the painful version above — same coverage, far less duplication.

```
pytest -v
```

Next: **[04-mocking](../04-mocking/)** — testing code that talks to APIs.
