from app.cbr import fetch_rates
from app.news import fetch_all_news
from app.rates_history import fetch_rates_history
from app.weather import fetch_weather


def main() -> None:
    print("=== Курсы ЦБ РФ ===")
    rates = fetch_rates()
    for code in ("USD", "EUR", "CNY"):
        if code in rates:
            print(f"{code}: {rates[code]:.2f} ₽")

    print("\n=== USD/RUB за 7 дней (Frankfurter) ===")
    for item in fetch_rates_history(days=7):
        print(f"{item['date']}: {item['rate']:.2f} ₽")

    print("\n=== Погода (Москва) ===")
    w = fetch_weather(55.7558, 37.6173)
    print(f"Температура: {w['temperature']} °C, ветер: {w['wind']} км/ч")

    print("\n=== Последние новости ===")
    for n in fetch_all_news(limit_per_feed=2)[:10]:
        print(f"[{n['source']}] {n['title']}")


if __name__ == "__main__":
    main()
