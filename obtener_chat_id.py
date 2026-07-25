import requests

from telegram_config import BOT_TOKEN

url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"

respuesta = requests.get(url, timeout=15)

print(respuesta.json())
