from datetime import date, timedelta

import requests

FRANKFURTER_URL = "https://api.frankfurter.dev/v2/rates"


def fetch_rates_history(
    base: str = "USD",
    quote: str = "RUB",
    days: int = 30,
) -> list[dict]:
    """Возвращает список {date, rate} за последние N дней."""
    end = date.today()
    start = end - timedelta(days=days)

    params = {
        "base": base,
        "quotes": quote,
        "from": start.isoformat(),
        "to": end.isoformat(),
    }

    r = requests.get(FRANKFURTER_URL, params=params, timeout=15)
    r.raise_for_status()
    data = r.json()

    # Frankfurter v2 возвращает плоский массив строк:
    # [{"date": "2026-01-01", "base": "USD", "quote": "RUB", "rate": 90.5}, ...]
    result = []
    for row in data:
        result.append({"date": row["date"], "rate": row["rate"]})

    return sorted(result, key=lambda x: x["date"])


if __name__ == "__main__":
    history = fetch_rates_history(days=7)
    for item in history:
        print(f"{item['date']}: {item['rate']:.2f} ₽")
