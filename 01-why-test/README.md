# 01 — Why test?

A **test** is just code that runs your other code and checks it did the right thing. That's it. No magic.

Why bother? Because you've already been "testing" — every time you run your script, eyeball the output, and think "yeah, looks right." Tests just write that check down so the computer can do it for you, every time, in under a second.

## The hook

Open [calculator.py](calculator.py). It has one function:

```python
def average(numbers):
    return sum(numbers) / len(numbers)
```

Looks fine, right? Sum the numbers, divide by how many there are. Five seconds of work. You'd ship this.

Now look at [test_calculator.py](test_calculator.py). Two tests:

- `average([2, 4, 6])` should equal `4`. ✅ Passes.
- `average([])` should equal `0`. ❌ Crashes with `ZeroDivisionError`.

The second test catches a bug you almost certainly didn't think about: an empty list. Without the test, you'd find out about this when a user uploads a CSV with no rows and your app dies in production.

## Try it

From this folder, run:

```
pytest -v
```

The `-v` flag is "verbose" — instead of dots and Fs, you'll see each test listed by name with `PASSED` or `FAILED` next to it. Much easier to read while you're learning.

```
test_calculator.py::test_average_of_three_numbers PASSED
test_calculator.py::test_average_of_empty_list_returns_zero FAILED
```

Below that, pytest shows the exact line that broke and why.

## Seeing more output

By default, pytest **hides all output from passing tests** — `print()` statements, logs, everything. That's on purpose: passing tests = no noise. You only see output when something's wrong.

While learning, that feels blind. Two ways to peek:

- `pytest -v -s` — `-s` means "don't capture stdout," so `print()` calls show up live. The tests here have a `print()` so you can see it light up.
- `pytest -v -rA` — `-rA` means "report all" — at the end, pytest prints a tidy summary with captured output for every test.

In real projects you'd remove the `print()` calls once you trust the test — they're a learning aid, not a habit.

## Better failure messages

Notice the comma in the assert:

```python
assert result == 0, f"expected 0 for an empty list, got {result}"
```

The text after the comma is shown if the assertion fails — useful when a test breaks six months from now and you've forgotten what it was checking. (Here the function crashes before `assert` runs, so pytest shows the `ZeroDivisionError` instead.)

## Fix it

Edit `calculator.py` so empty lists return `0`:

```python
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
```

Run `pytest` again. Both pass. You just used a test to drive a real fix.

## The takeaway

Tests are cheap insurance. They take a minute to write and they catch the bugs you didn't think of — especially the boring edge cases (empty, zero, negative, missing).

Next: **[02-pytest-basics](../02-pytest-basics/)** — how `pytest` actually works.
