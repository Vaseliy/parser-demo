import json
from pathlib import Path

from app.charts import plot_rate_history
from app.config import RATE_CHANGE_THRESHOLD
from app.news import fetch_all_news
from app.rates_history import fetch_rates_history
from app.vk_notify import send_vk_message

STATE_FILE = Path("state.json")
KEYWORDS = ("доллар", "рубль", "цб", "санкци", "нефт", "ставк", "инфляц")


def load_state() -> dict:
    if not STATE_FILE.exists():
        return {}
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(state: dict) -> None:
    STATE_FILE.write_text(
        json.dumps(state, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def get_current_rate() -> float | None:
    history = fetch_rates_history(days=3)
    if not history:
        return None
    return history[-1]["rate"]


def find_reason(news: list[dict]) -> str | None:
    for item in news:
        title = item.get("title", "").lower()
        if any(kw in title for kw in KEYWORDS):
            return item.get("title")
    return None


def main() -> None:
    state = load_state()
    prev_rate = state.get("usd_rub")

    current_rate = get_current_rate()
    if current_rate is None:
        print("Не удалось получить текущий курс")
        return

    if prev_rate is None:
        state["usd_rub"] = current_rate
        save_state(state)
        print(f"Первый запуск. Курс USD/RUB: {current_rate:.2f}")
        return

    change_pct = (current_rate - prev_rate) / prev_rate * 100
    print(f"Курс: {current_rate:.2f} (было {prev_rate:.2f}, изменение {change_pct:+.2f}%)")

    if abs(change_pct) >= RATE_CHANGE_THRESHOLD:
        news = fetch_all_news(limit_per_feed=3)
        reason = find_reason(news)

        direction = "📈 вырос" if change_pct > 0 else "📉 просел"
        text = f"⚠️ USD/RUB {direction} на {change_pct:+.2f}%\n"
        text += f"Текущий курс: {current_rate:.2f} ₽ (было {prev_rate:.2f} ₽)\n"
        if reason:
            text += f"\nВозможная причина: {reason}"
        else:
            text += "\nПричина в новостях пока не найдена."

        chart_path = plot_rate_history(days=7, filename="usd_rub_7d.png")
        send_vk_message(text, attachment_path=str(chart_path))
        print("Уведомление с графиком отправлено в ВК")

    state["usd_rub"] = current_rate
    save_state(state)


if __name__ == "__main__":
    main()
