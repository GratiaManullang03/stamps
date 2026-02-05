import os
import requests
from datetime import datetime
from dotenv import load_dotenv

def get_forecast():
    load_dotenv()
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        print("Kesalahan: Tidak ada API key yang valid di file .env")
        return

    url = f"http://api.openweathermap.org/data/2.5/forecast?q=Jakarta,ID&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        print("Weather Forecast:")

        seen_dates = set()
        count = 0
        for entry in data['list']:
            dt = datetime.fromtimestamp(entry['dt'])
            date_str = dt.strftime("%a, %d %b %Y")

            if date_str not in seen_dates:
                temp = entry['main']['temp']
                print(f"{date_str}: {temp:.2f}°C")
                seen_dates.add(date_str)
                count += 1

            if count >= 6:
                break

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")

if __name__ == "__main__":
    get_forecast()
