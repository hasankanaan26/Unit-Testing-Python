# 04 — Mocking

## The problem

Open [weather_app.py](weather_app.py). It calls a weather API over the internet:

```python
def fetch_weather(city):
    url = f"https://api.example.com/weather?city={city}"
    response = urlopen(url)
    return json.loads(response.read())

def get_temperature(city):
    return fetch_weather(city)["temp_celsius"]
```

If you tried to test this normally, you'd hit three problems:

1. The test needs an internet connection.
2. The API might be down, rate-limit you, or return different data tomorrow — your tests would pass and fail randomly.
3. HTTP calls are slow. 200ms each adds up over hundreds of tests.

A test should be fast, deterministic, and runnable on a plane. So you don't actually call the API.

## What's a mock?

A **mock** is a fake stand-in for something real (an API, a database, the clock). You swap the real thing out for a fake that returns whatever you want, just for the duration of one test.

Python has this built in: `unittest.mock.patch`. Use it as a context manager:

```python
from unittest.mock import patch

with patch("weather_app.fetch_weather", return_value={"temp_celsius": 22}):
    result = get_temperature("london")
assert result == 22
```

Inside the `with` block, `weather_app.fetch_weather` is replaced. `get_temperature` calls it as usual but gets back `{"temp_celsius": 22}` — no HTTP, instant. When the `with` block ends, the real function is restored automatically.

## The string argument matters

`"weather_app.fetch_weather"` is the **path** to the thing you're replacing, in `module.name` form. Get it wrong and `patch` silently replaces nothing — the real function runs anyway.

Rule of thumb: **patch where it's looked up, not where it's defined**. `get_temperature` looks up `fetch_weather` inside the `weather_app` module, so that's what we patch.

## Testing branches

Once you can fake the return value, you can test the logic that depends on it. [test_weather_app.py](test_weather_app.py) has three tests — one for `get_temperature`, one for "cold day → bring a jacket," one for "warm day → don't." All run instantly with no network.

```
pytest -v
```

Next: **[05-what-to-test](../05-what-to-test/)** — practical guidance on what's worth testing.
