# These four lines tell Python "look in this folder for imports."
# Most projects don't need them — see the lesson 02 README for context.
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from calculator import average


# Each test function name must start with "test_" so pytest discovers it.
def test_average_of_three_numbers():
    # Step 1: call the function we want to check.
    result = average([2, 4, 6])
    # Step 2: print so we can see what came back when running `pytest -s`.
    print(f"average([2, 4, 6]) returned {result}")
    # Step 3: assert the result is what we expected. The string after the
    # comma is the failure message — shown only if the assertion fails.
    assert result == 4, f"expected 4, got {result}"


def test_average_of_empty_list_returns_zero():
    # This call actually crashes inside `average()` because of a bug.
    # That's the whole point of this lesson — read the README.
    result = average([])
    print(f"average([]) returned {result}")
    assert result == 0, f"expected 0 for an empty list, got {result}"
