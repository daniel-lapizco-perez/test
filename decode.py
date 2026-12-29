import base64

with open("data.json", "r") as file:
    base64_string = file.read()

# Eliminar encabezado
#base64_string = base64_string.split(",", 1)[1]

file_data = base64.b64decode(base64_string)

with open("jeremy.png", "wb") as file:
    file.write(file_data)