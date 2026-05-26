import requests
from groq import Groq
from config import GROQ_API_KEY, WEATHER_API_KEY, SLACK_WEBHOOK


def get_weather(city):
    url="http://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    name = data["name"]
    temp = data["main"]["temp"]
    weath_descr = data["weather"][0]["description"]

    return data, name, temp, weath_descr


def get_summary(name, temp, description):
    client = Groq(api_key=GROQ_API_KEY)
    prompt = f"Give me a short friendly weather summary for {name}. The temperature is {temp}°C and conditions are {description}"

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def post_to_slack(message):
    requests.post(SLACK_WEBHOOK, json={"text": message})


if __name__ == "__main__":
    data, name, temp, description = get_weather("London")
    summary = get_summary(name, temp, description)
    post_to_slack(summary)
    print("Weather summary posted to Slack successfully.")