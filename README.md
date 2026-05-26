# Weather Bot

A Python automation that fetches live weather data, generates a human-friendly AI summary using Groq, and posts it automatically to a Slack channel.


## How It Works

1. Fetches real-time weather data for any city using the OpenWeather API
2. Sends the weather data to Groq AI which generates a friendly human summary
3. Posts the summary automatically to a Slack channel


## Technologies Used

- Python
- OpenWeatherMap API
- Groq AI API (llama-3.3-70b-versatile)
- Slack Incoming Webhooks


## Setup

1. Clone the repository
```
git clone https://github.com/dashya-bit9/weather-bot.git
```

2. Create and activate a virtual environment 
```
python3 -m venv venv 
source venv/bin/activate
```

> On Windows use : 'venv\Scripts\activate'

3. Install dependencies
```
pip install -r requirements.txt
```

4. Rename 'config.example.py' to 'config.py' and add your API keys
```
GROQ_API_KEY = "your_groq_api_key_here"
WEATHER_API_KEY = "your_weather_api_key_here"
SLACK_WEBHOOK = "your_slack_webhook_url_here"
```

5. Run the bot
```
python3 main.py
```

> If 'python3' doesn't work, try 'python main.py'


## Usage

By default, the bot fetches weather for London. To change the city, open 'main.py' and update this line:

```python
data, name, temp, description = get_weather("London")
```

Replace '"London'" with any city you want.
