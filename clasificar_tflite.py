import cv2
import numpy as np

from ai_edge_litert.interpreter import Interpreter

# ===============================
# Cargar modelo
# ===============================

interpreter = Interpreter(
    model_path="modelo_jitomate_v1.tflite"
)

interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# ===============================
# Clases
# ===============================

clases = [
    "Alternaria",
    "Jitomate_Sano",
    "Moho_de_la_Hoja",
    "Tizon_Tardio"
]

# ===============================
# Leer imagen
# ===============================

imagen = cv2.imread("prueba en vivo.jpg")

if imagen is None:
    raise FileNotFoundError("No se encontró la imagen.")

imagen = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

imagen = cv2.resize(imagen, (224,224))

imagen = np.expand_dims(imagen, axis=0).astype(np.float32)

# IMPORTANTE:
# No aplicar preprocess_input,
# el modelo ya lo realiza internamente.

# ===============================
# Inferencia
# ===============================

interpreter.set_tensor(
    input_details[0]["index"],
    imagen
)

interpreter.invoke()

pred = interpreter.get_tensor(
    output_details[0]["index"]
)

indice = np.argmax(pred)

confianza = pred[0][indice] * 100

print("\n=========================")
print("RESULTADO")
print("=========================")

print(f"Clase detectada : {clases[indice]}")
print(f"Confianza       : {confianza:.2f}%")

print("\nProbabilidades:\n")

for nombre, prob in zip(clases, pred[0]):
    print(f"{nombre:20} {prob*100:.2f}%")
