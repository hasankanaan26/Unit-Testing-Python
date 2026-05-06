# 05 — What to test

You now know enough mechanics to write tests. The harder question is: what's actually worth testing?

Beginners often swing to extremes — "test nothing" or "test every line." Neither is useful. Here's how to think about it.

## Test the logic you wrote

Write tests for **your** functions, especially the ones with branches, edge cases, or arithmetic. If a function makes a decision (`if x: ... else: ...`), cover both branches. If it transforms data, run it with realistic inputs.

## Test the boring edge cases

Most bugs hide in inputs people forget about:

- **Empty:** empty list, empty string, empty dict, `None`.
- **Zero:** `0`, `0.0`, division by zero.
- **Negative:** what if someone passes `-5`?
- **Huge:** very long strings, very large numbers.
- **Wrong shape:** a string where you expected a number, etc.

You don't need every one of these for every function — just the ones that could plausibly happen in your app.

## Don't test the language or the library

Don't write a test that proves `len([1, 2, 3]) == 3`. That's testing Python, not your code. Same with trusted libraries — don't test that `requests.get` makes an HTTP request. The maintainers already did.

## Don't test trivial getters and setters

```python
def get_name(self):
    return self.name
```

A test for that adds noise without catching anything. Skip.

## If a test is hard to write, the code is probably the problem

Worth internalizing: if you can't figure out how to test a function, it's often a sign the function does too much, depends on too many things, or hides important behavior behind side effects. Refactoring the code is usually easier than wrestling with a giant test.

## Next steps

You've covered the essentials. When you want to go further:

- **`pytest.mark.parametrize`** — run the same test with many inputs without copy-pasting.
- **`conftest.py`** — share fixtures across multiple test files.
- **`pytest --cov`** (the `coverage` plugin) — see which lines of your code aren't tested yet.
- **TDD (test-driven development)** — write the test *before* the code. Some people swear by it; try it on a small feature and decide for yourself.

Good docs for all of these at [docs.pytest.org](https://docs.pytest.org). You now have the foundation to read them.

Good luck.
