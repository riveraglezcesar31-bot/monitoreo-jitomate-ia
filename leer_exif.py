from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

RUTA = "imagenes/tizon.jpg"

imagen = Image.open(RUTA)

exif = imagen.getexif()

if not exif:
    print("La imagen no contiene datos EXIF.")
    raise SystemExit

print("Metadatos EXIF encontrados:\n")

for tag_id, valor in exif.items():
    tag = TAGS.get(tag_id, tag_id)
    print(f"{tag}: {valor}")
