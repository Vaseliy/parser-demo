from datetime import datetime

import feedparser

# Все RSS-ленты, которые мы собираем.
# Список можно расширять бесконечно.
RSS_FEEDS = {
    # ЦБ РФ
    "cbr_news": "http://www.cbr.ru/rss/RssNews",
    "cbr_press": "http://www.cbr.ru/rss/RssPress",
    "cbr_currency": "http://www.cbr.ru/rss/RssCurrency",
    # Коммерсантъ
    "kommersant_economics": "https://www.kommersant.ru/rss/section-economics.xml",
    # Ведомости
    "vedomosti_macro": "https://www.vedomosti.ru/rss/rubric/economics/macro",
    # Профинанс
    "profinance_econom": "https://www.profinance.ru/econom.xml",
    "profinance_fond": "https://www.profinance.ru/fond.xml",
    # Финам
    "finam_news": "https://www.finam.ru/analysis/conews/rsspoint/",
}


def fetch_all_news(limit_per_feed: int = 5) -> list[dict]:
    """Собирает последние новости со всех RSS-лент."""
    all_items = []
    for source, url in RSS_FEEDS.items():
        try:
            feed = feedparser.parse(url)
            if feed.bozo and not feed.entries:
                # фид сломан или недоступен
                continue
            for entry in feed.entries[:limit_per_feed]:
                published = entry.get("published", "")
                # Приводим дату к ISO, если получится
                parsed_time = entry.get("published_parsed")
                if parsed_time:
                    published_iso = datetime(*parsed_time[:6]).isoformat()
                else:
                    published_iso = published

                all_items.append({
                    "source": source,
                    "title": entry.get("title", "").strip(),
                    "link": entry.get("link", ""),
                    "published": published_iso,
                })
        except Exception:
            # один упавший фид не должен ломать остальные
            continue

    return all_items


if __name__ == "__main__":
    news = fetch_all_news(limit_per_feed=3)
    for n in news[:15]:
        print(f"[{n['source']}] {n['title']}")
