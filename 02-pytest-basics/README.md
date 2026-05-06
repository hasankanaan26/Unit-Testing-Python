# 02 — pytest basics

You ran `pytest` in the last lesson. Now let's understand what it actually did when you typed that command.

## How pytest finds tests

pytest follows simple naming rules. Run `pytest` in a folder, and it:

1. Finds every file whose name **starts with `test_`** (e.g. `test_string_utils.py`).
2. Inside those files, finds every function whose name **starts with `test_`** (e.g. `def test_count_vowels_simple()`).
3. Runs each function. If no exception fires, the test passes. If an `assert` fails or any other exception fires, the test fails.

That's the entire discovery rule. No registration, no decorators, no config file.

## What `assert` actually is

An **assertion** is a plain Python statement that checks something is true. If it isn't, Python raises `AssertionError` and the program stops:

```python
assert 1 + 1 == 2  # fine, nothing happens
assert 1 + 1 == 3  # AssertionError
```

`assert` is built into Python — pytest didn't invent it. pytest just *catches* those errors and turns them into a readable test report.

## The example

[string_utils.py](string_utils.py) has two simple functions:

- `reverse_words("hello world")` → `"world hello"`
- `count_vowels("hello")` → `2`

[test_string_utils.py](test_string_utils.py) has 5 tests for them. Every test follows the same shape:

```python
def test_something():
    result = function_under_test(input)
    assert result == expected, "message if it fails"
```

That's the bread and butter. Most tests you'll ever write look like this.

## Running it

From this folder:

```
pytest -v
```

You can also run a single file or single test, which is handy when only one is failing:

```
pytest -v test_string_utils.py
pytest -v test_string_utils.py::test_count_vowels_simple
```

## A note on those `sys.path` lines

The preamble at the top of the test file:

```python
sys.path.insert(0, str(Path(__file__).resolve().parent))
```

…tells Python "also look in this folder when importing." pytest usually figures this out on its own, but on some setups it doesn't — this is the simplest workaround so each lesson stays self-contained. Don't overthink it.

Next: **[03-fixtures](../03-fixtures/)** — sharing setup code between tests.
