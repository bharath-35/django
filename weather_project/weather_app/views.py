import requests
from django.shortcuts import render

API_KEY = "2e7ee91c68a10c66b500ca7443d35475"
def weather_view(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if str(data.get("cod")) == "200":
            weather_data = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"].title()
            }
        else:
            error = data.get("message", "City not found")

    return render(request, "weather.html", {
        "weather": weather_data,
        "error": error
    })