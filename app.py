
from flask import Flask, render_template, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("WEATHER_API_KEY")

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name."

        elif not API_KEY:
            error = "API key is not configured."

        else:
            url = "https://api.openweathermap.org/data/2.5/weather"

            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }

            try:
                response = requests.get(
                    url, params=params, timeout=10
                )

                if response.status_code == 404:
                    error = "City not found. Try another city."

                else:
                    response.raise_for_status()
                    data = response.json()

                    weather = {
                        "city": data["name"],
                        "country": data["sys"]["country"],
                        "temperature": data["main"]["temp"],
                        "condition": data["weather"][0]["description"],
                        "humidity": data["main"]["humidity"],
                        "wind": data["wind"]["speed"],
                        "icon": data["weather"][0]["icon"]
                    }

            except requests.exceptions.RequestException:
                error = "Unable to fetch weather. Try again."

    return render_template(
        "index.html", weather=weather, error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
