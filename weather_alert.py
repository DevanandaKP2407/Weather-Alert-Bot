import os
import requests
import smtplib
from email.message import EmailMessage

iAPI_KEY = os.environ["WEATHER_API_KEY"]
EMAIL = os.environ["EMAIL_ADDRESS"]
PASSWORD = os.environ["EMAIL_PASSWORD"]

CITY = "Thiruvananthapuram"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

temperature = data["main"]["temp"]
weather = data["weather"][0]["main"]

alert_needed = False
reason = ""

if temperature > 35:
    alert_needed = True
    reason += f"High Temperature Alert! Current temperature: {temperature}°C\n"

if weather.lower() in ["rain", "drizzle", "thunderstorm"]:
    alert_needed = True
    reason += f"Rain Alert! Current condition: {weather}\n"

if alert_needed:
    msg = EmailMessage()

    msg["Subject"] = "Weather Alert 🚨"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    msg.set_content(
        f"""
Weather Alert for {CITY}

Temperature: {temperature}°C
Condition: {weather}

{reason}
"""
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, PASSWORD)
        smtp.send_message(msg)

    print("✅ Alert email sent")

else:
    print("✅ No alert needed")