import xml.etree.ElementTree as ET
from datetime import date

import requests

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"


def fetch_rates(on_date: date | None = None) -> dict[str, float]:
    """Курсы валют к рублю на дату (по умолчанию — сегодня)."""
    params = {}
    if on_date:
        params["date_req"] = on_date.strftime("%d/%m/%Y")

    r = requests.get(CBR_URL, params=params, timeout=10)
    r.raise_for_status()

    # ЦБ отдаёт windows-1251
    r.encoding = "windows-1251"
    root = ET.fromstring(r.text)

    rates: dict[str, float] = {}
    for valute in root.findall("Valute"):
        code = valute.findtext("CharCode")
        nominal_text = valute.findtext("Nominal") or "1"
        value_text = valute.findtext("Value")
        if not code or not value_text:
            continue
        nominal = int(nominal_text)
        value = float(value_text.replace(",", "."))
        rates[code] = value / nominal
    return rates


if __name__ == "__main__":
    rates = fetch_rates()
    for code in ("USD", "EUR", "CNY"):
        if code in rates:
            print(f"{code}: {rates[code]:.2f} ₽")
