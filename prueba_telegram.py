import requests

from telegram_config import BOT_TOKEN, CHAT_ID

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

datos = {
    "chat_id": CHAT_ID,
    "text": "✅ Prueba exitosa desde Raspberry Pi 4"
}

respuesta = requests.post(
    url,
    data=datos,
    timeout=15
)

respuesta.raise_for_status()

print("Mensaje enviado correctamente.")
