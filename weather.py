import requests

city = input("Enter city name: ")

url = "https://wttr.in/" + city + "?format=j1"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data = response.json()

    current = data["current_condition"][0]

    print("\nWeather Report")
    print("City:", city)
    print("Temperature:", current["temp_C"], "°C")
    print("Feels Like:", current["FeelsLikeC"], "°C")
    print("Humidity:", current["humidity"], "%")
    print("Wind Speed:", current["windspeedKmph"], "km/h")
    print("Condition:", current["weatherDesc"][0]["value"])

    print("\nForecast")
    for day in data["weather"][:5]:
        print(
            day["date"],
            "Min:", day["mintempC"], "°C",
            "Max:", day["maxtempC"], "°C"
        )

except Exception:
    print("Unable to get weather. Check your internet or city name.")