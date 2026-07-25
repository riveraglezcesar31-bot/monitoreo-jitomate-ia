import os
from datetime import datetime

import cv2
import numpy as np
import requests

from ai_edge_litert.interpreter import Interpreter
from telegram_config import BOT_TOKEN, CHAT_ID


MODELO = "modelo_jitomate_v1.tflite"
CARPETA_IMAGENES = "imagenes"
CARPETA_PROCESADAS = "imagenes_procesadas"
CLASES = [
    "Alternaria",
    "Jitomate_Sano",
    "Moho_de_la_Hoja",
    "Tizon_Tardio"
]

NOMBRES = {
    "Alternaria": "Alternaria (Tizón temprano)",
    "Jitomate_Sano": "Jitomate sano",
    "Moho_de_la_Hoja": "Moho de la hoja",
    "Tizon_Tardio": "Tizón tardío"
}

EXTENSIONES = (".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG")


# ==========================
# CARGAR MODELO
# ==========================

print("Cargando modelo...")

interpreter = Interpreter(model_path=MODELO)
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

print("Modelo cargado correctamente.")


# ==========================
# CLASIFICAR IMAGEN
# ==========================

def clasificar_imagen(ruta):
    imagen = cv2.imread(ruta)

    if imagen is None:
        raise ValueError(f"No se pudo leer la imagen: {ruta}")

    imagen = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
    imagen = cv2.resize(imagen, (224, 224))
    imagen = np.expand_dims(imagen, axis=0).astype(np.float32)

    # No usar preprocess_input:
    # el modelo ya lo contiene internamente.

    interpreter.set_tensor(
        input_details[0]["index"],
        imagen
    )

    interpreter.invoke()

    predicciones = interpreter.get_tensor(
        output_details[0]["index"]
    )[0]

    indice = int(np.argmax(predicciones))

    return (
        CLASES[indice],
        float(predicciones[indice] * 100)
    )


# ==========================
# TELEGRAM
# ==========================

def enviar_alerta(ruta_imagen, archivo, clase, confianza):
    fecha = datetime.now().strftime("%d/%m/%Y")
    hora = datetime.now().strftime("%H:%M:%S")

    mensaje = (
        "🚨 ANOMALÍA DETECTADA\n\n"
        "🌱 Cultivo: Jitomate\n"
        f"🦠 Diagnóstico: {NOMBRES[clase]}\n"
        f"📊 Confianza: {confianza:.2f}%\n"
        f"📷 Archivo: {archivo}\n"
        f"📅 Fecha: {fecha}\n"
        f"🕒 Hora: {hora}\n\n"
        "⚠️ Se recomienda realizar una inspección "
        "visual de la zona."
    )

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    with open(ruta_imagen, "rb") as foto:
        respuesta = requests.post(
            url,
            data={
                "chat_id": CHAT_ID,
                "caption": mensaje
            },
            files={
                "photo": foto
            },
            timeout=30
        )

    respuesta.raise_for_status()


# ==========================
# PROCESAR CARPETA
# ==========================

archivos = sorted(
    archivo
    for archivo in os.listdir(CARPETA_IMAGENES)
    if archivo.endswith(EXTENSIONES)
)

print(f"\nImágenes encontradas: {len(archivos)}\n")

for numero, archivo in enumerate(archivos, start=1):

    ruta = os.path.join(
        CARPETA_IMAGENES,
        archivo
    )

    try:
        clase, confianza = clasificar_imagen(ruta)

        print("=" * 55)
        print(f"Imagen {numero}/{len(archivos)}")
        print(f"Archivo   : {archivo}")
        print(f"Resultado : {NOMBRES[clase]}")
        print(f"Confianza : {confianza:.2f}%")

        if clase != "Jitomate_Sano":

            print("Enviando alerta a Telegram...")

            enviar_alerta(
                ruta,
                archivo,
                clase,
                confianza
            )

            print("Alerta enviada correctamente.")

        else:
            print(
                "Planta sana. "
                "No se envía notificación."
            )
        # ==========================================
        # MOVER IMAGEN YA PROCESADA
        # ==========================================

        destino = os.path.join(
            CARPETA_PROCESADAS,
            archivo
        )

        os.replace(ruta, destino)

        print("Imagen movida a imagenes_procesadas.")

    except Exception as error:
        print(f"ERROR procesando {archivo}: {error}")

