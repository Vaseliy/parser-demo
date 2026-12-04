import requests

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_weather(lat: float, lon: float) -> dict:
    """Текущая погода по координатам."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m,weather_code",
        "timezone": "auto",
    }
    r = requests.get(OPEN_METEO_URL, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    current = data.get("current", {})
    return {
        "temperature": current.get("temperature_2m"),
        "wind": current.get("wind_speed_10m"),
        "code": current.get("weather_code"),
        "time": current.get("time"),
    }


if __name__ == "__main__":
    # Москва
    w = fetch_weather(55.7558, 37.6173)
    print(f"Температура: {w['temperature']} °C")
    print(f"Ветер: {w['wind']} км/ч")
    print(f"Код погоды: {w['code']}")
