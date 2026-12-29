from itertools import count

from PIL import Image, ImageDraw
import os

from numpy import sort

def image_to_aste(image_path, ancho_nuevo=100, umbral=128):
    ruta_salida = os.path.join(os.path.expanduser("~"), "banner.txt")
    img = Image.open(image_path)

    ancho_original, alto_original = img.size
    relacion = alto_original / ancho_original
    alto_nuevo = int(ancho_nuevo * relacion * 0.55)
    img = img.resize((ancho_nuevo, alto_nuevo))


    pixeles = img.convert("RGB").get_flattened_data()
    #print(pixeles)

    caracteres = ""
    #caracteres = "".join(["*" if pixel < umbral / 2  else "#" if pixel >= umbral / 2 and pixel < umbral else "." if pixel >= umbral and pixel < 200 else "$" if pixel >= 200 and pixel < 255 else "@" if pixel == 255 else " " for pixel in pixeles])

    for pixel in pixeles:
        r, g, b = pixel
        caracteres += f"\033[38;2;{r};{g};{b}m*\033[0m" 

    print(caracteres)
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(caracteres)

# Ejecuta esto una sola vez para generar el archivo
image_to_aste("sleep.jpg")