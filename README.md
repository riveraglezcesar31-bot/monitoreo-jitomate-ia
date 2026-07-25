# Sistema de monitoreo de cultivos de jitomate mediante Inteligencia Artificial

Proyecto de titulación enfocado en el monitoreo de cultivos de jitomate mediante visión artificial y redes neuronales, utilizando una Raspberry Pi 4 como unidad de procesamiento.

El sistema utiliza un modelo basado en MobileNetV2 para clasificar imágenes de hojas de jitomate y detectar posibles anomalías.

## Clases identificadas

El modelo actualmente clasifica cuatro categorías:

- Alternaria (Tizón temprano)
- Moho de la hoja
- Tizón tardío
- Jitomate sano

## Funcionamiento del sistema

El flujo actual es:

1. Las imágenes son almacenadas en la carpeta `imagenes/`.
2. La Raspberry Pi monitorea automáticamente la llegada de nuevas imágenes.
3. OpenCV realiza la lectura y preparación de la imagen.
4. LiteRT ejecuta el modelo MobileNetV2 convertido a TensorFlow Lite.
5. El sistema determina la clase y porcentaje de confianza.
6. Si se detecta una anomalía, se envía una alerta mediante Telegram.
7. La alerta incluye la fotografía, diagnóstico, confianza, fecha y hora.
8. La imagen analizada se mueve a `imagenes_procesadas/` para evitar procesarla nuevamente.

## Tecnologías utilizadas

- Raspberry Pi 4
- Python
- OpenCV
- NumPy
- TensorFlow / Keras
- MobileNetV2
- TensorFlow Lite / LiteRT
- Telegram Bot API
- systemd

## Modelo de inteligencia artificial

El modelo fue desarrollado mediante aprendizaje por transferencia utilizando MobileNetV2.

Las imágenes utilizadas durante el entrenamiento fueron redimensionadas a:

`224 x 224 píxeles`

El modelo entrenado fue convertido al formato:

`modelo_jitomate_v1.tflite`

para permitir su ejecución local en una Raspberry Pi 4.

## Automatización

El programa `monitor_imagenes.py` supervisa automáticamente la carpeta de entrada.

Cuando se detecta una nueva fotografía, se ejecuta el proceso de clasificación.

El monitor se inicia automáticamente al encender la Raspberry Pi mediante un servicio de `systemd`.

## Estructura principal

proyecto_ia/
- clasificar_tflite.py
- procesar_carpeta.py
- monitor_imagenes.py
- modelo_jitomate_v1.tflite
- requirements.txt
- imagenes/
- imagenes_procesadas/

## Seguridad

Las credenciales utilizadas para Telegram no se almacenan en el repositorio.

El archivo:

`telegram_config.py`

se encuentra excluido mediante `.gitignore`.

## Trabajo pendiente

- Integración de fotografías reales capturadas con DJI Mini 3.
- Extracción de coordenadas GPS mediante metadatos EXIF.
- Incorporación de coordenadas a las alertas de Telegram.
- Pruebas con fotografías tomadas directamente en campo.
- Evaluación del modelo bajo condiciones reales de iluminación, distancia y orientación.

## Estado actual

El prototipo actualmente permite realizar:

**Detección automática de imagen → clasificación mediante IA → identificación de anomalía → alerta mediante Telegram → almacenamiento de imagen procesada.**
