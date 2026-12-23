import sys
import requests

URL = "https://wttr.in/{city}?format=j1"
TIMEOUT = 10


def fetch_weather(city):
    try:
        r = requests.get(URL.format(city=city), timeout=TIMEOUT)
    except requests.Timeout:
        raise RuntimeError("timeout")
    except requests.ConnectionError:
        raise RuntimeError("no connection")
    if r.status_code == 404:
        raise RuntimeError(f"city not found: {city}")
    if r.status_code != 200:
        raise RuntimeError(f"http {r.status_code}")
    data = r.json()
    if not data.get("current_condition"):
        raise RuntimeError(f"city not found: {city}")
    return data


def format_weather(data):
    cur = data["current_condition"][0]
    area = (data.get("nearest_area") or [{}])[0]
    name = (area.get("areaName") or [{}])[0].get("value", "—")
    country = (area.get("country") or [{}])[0].get("value", "")
    desc = (cur.get("weatherDesc") or [{}])[0].get("value", "—")
    return (
        f"\n{name}, {country}\n"
        f"  {desc}\n"
        f"  temp:      {cur.get('temp_C')} °C\n"
        f"  feels:     {cur.get('FeelsLikeC')} °C\n"
        f"  wind:      {cur.get('windspeedKmph')} km/h\n"
        f"  humidity:  {cur.get('humidity')} %\n"
        f"  pressure:  {cur.get('pressure')} hPa\n"
    )


def main():
    print("weather — enter city (q to quit)")
    while True:
        try:
            city = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not city or city.lower() in {"q", "quit", "exit"}:
            break
        try:
            print(format_weather(fetch_weather(city)))
        except RuntimeError as e:
            print(f"error: {e}\n")


if __name__ == "__main__":
    sys.exit(main())