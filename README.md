# parser-demo

Сбор данных из открытых источников без API-ключей.

## Что собирает

- **Курсы ЦБ РФ** (`app/cbr.py`) — официальный XML, windows-1251.
- **История USD/RUB** (`app/rates_history.py`) — Frankfurter, JSON.
- **Новости** (`app/news.py`) — RSS (ЦБ, Коммерсантъ, Ведомости, Профинанс, Финам).
- **Погода** (`app/weather.py`) — Open-Meteo, JSON.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app
