import os
import time
import subprocess

CARPETA_IMAGENES = "/home/rna1/proyecto_ia/imagenes"

EXTENSIONES = (
    ".jpg",
    ".jpeg",
    ".png",
    ".JPG",
    ".JPEG",
    ".PNG"
)

print("=" * 55)
print("SISTEMA DE MONITOREO DE CULTIVO")
print("=" * 55)
print("Esperando nuevas imágenes...")
print("Presiona Ctrl + C para detener el sistema.")
print()


while True:
    try:
        imagenes = [
            archivo
            for archivo in os.listdir(CARPETA_IMAGENES)
            if archivo.endswith(EXTENSIONES)
        ]

        if imagenes:
            print(
                f"\nSe detectaron {len(imagenes)} "
                "imagen(es) nueva(s)."
            )

            print("Iniciando procesamiento...\n")

            subprocess.run(
                [
                    "/home/rna1/proyecto_ia/venv/bin/python",
                    "/home/rna1/proyecto_ia/procesar_carpeta.py"
                ],
                cwd="/home/rna1/proyecto_ia",
                check=False
            )

            print("\nProcesamiento finalizado.")
            print("Esperando nuevas imágenes...\n")

        time.sleep(5)

    except KeyboardInterrupt:
        print("\nMonitor detenido por el usuario.")
        break

    except Exception as error:
        print(f"Error en el monitor: {error}")
        time.sleep(5)
