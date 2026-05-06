from pathlib import Path
import sys
# `patch` is the tool we use to swap a real function for a fake.
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from weather_app import get_temperature, should_bring_jacket


def test_get_temperature_returns_value_from_api():
    # Inside the `with` block, `weather_app.fetch_weather` is replaced with
    # a fake that returns {"temp_celsius": 22}. No real HTTP call is made.
    # When the block exits, the real function is automatically restored.
    with patch("weather_app.fetch_weather", return_value={"temp_celsius": 22}):
        result = get_temperature("london")
    assert result == 22, f"expected 22, got {result}"


def test_should_bring_jacket_when_cold():
    # Same patch, different fake return value — lets us drive the cold-day
    # branch of `should_bring_jacket` deterministically.
    with patch("weather_app.fetch_weather", return_value={"temp_celsius": 5}):
        result = should_bring_jacket("london")
    assert result is True, f"expected True for 5°C, got {result}"


def test_should_not_bring_jacket_when_warm():
    # And the warm-day branch.
    with patch("weather_app.fetch_weather", return_value={"temp_celsius": 25}):
        result = should_bring_jacket("london")
    assert result is False, f"expected False for 25°C, got {result}"
