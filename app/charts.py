from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # без GUI, только файлы

import matplotlib.pyplot as plt  # noqa: E402

from app.rates_history import fetch_rates_history  # noqa: E402

CHARTS_DIR = Path("charts")
CHARTS_DIR.mkdir(exist_ok=True)


def plot_rate_history(days: int = 30, filename: str = "usd_rub.png") -> Path:
    """Рисует график USD/RUB за N дней и сохраняет в charts/."""
    history = fetch_rates_history(days=days)
    if not history:
        raise RuntimeError("Нет данных для графика")

    dates = [item["date"] for item in history]
    rates = [item["rate"] for item in history]

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(dates, rates, marker="o", linewidth=2, markersize=4)
    ax.set_title(f"USD/RUB за {days} дней")
    ax.set_xlabel("Дата")
    ax.set_ylabel("Курс, ₽")
    ax.grid(True, alpha=0.3)

    # Разрежаем подписи по оси X, чтобы не наезжали
    step = max(1, len(dates) // 10)
    ax.set_xticks(dates[::step])
    ax.tick_params(axis="x", rotation=45)

    fig.tight_layout()
    out_path = CHARTS_DIR / filename
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    path = plot_rate_history(days=30)
    print(f"График сохранён: {path}")
