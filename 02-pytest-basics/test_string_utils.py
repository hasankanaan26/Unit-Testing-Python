# sys.path workaround so Python finds string_utils.py in this folder.
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from string_utils import reverse_words, count_vowels


# Every test follows the same shape: call, capture result, assert.
def test_reverse_words_two_words():
    result = reverse_words("hello world")
    # !r calls repr() — adds quotes around strings so failure messages
    # like "expected 'world hello', got 'world hello '" are unambiguous.
    assert result == "world hello", f"expected 'world hello', got {result!r}"


def test_reverse_words_single_word():
    # An edge case: a single word should come out unchanged.
    result = reverse_words("python")
    assert result == "python", f"expected 'python', got {result!r}"


def test_count_vowels_simple():
    result = count_vowels("hello")
    assert result == 2, f"expected 2, got {result}"


def test_count_vowels_handles_uppercase():
    # Catches case-sensitivity bugs — easy to miss without a test for it.
    result = count_vowels("AEIOU")
    assert result == 5, f"expected 5, got {result}"


def test_count_vowels_empty_string():
    # Edge case: empty input should not crash.
    result = count_vowels("")
    assert result == 0, f"expected 0, got {result}"
