"""
Este archivo recibe un archivo de entrada con palabras separadas por espacios
y cuenta cuántas veces aparece cada palabra. Los resultados se escriben en
un archivo llamado WordCountResults.txt.
"""

import sys

# Nombres de los archivos
INPUT_FILE = "FileWithWords.txt"
OUTPUT_FILE = "WordCountResults.txt"

# Leemos las palabras del archivo
try:
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        raise ValueError("El archivo está vacío")

    palabras = content.split()

except FileNotFoundError:
    print("Error: No se encontró el archivo de entrada.")
    sys.exit(1)

except ValueError:
    print("Error: El archivo no contiene palabras válidas.")
    sys.exit(1)

# Contamos las palabras
word_count = {}

for palabra in palabras:
    palabra = palabra.lower()  # normalizamos (opcional)
    word_count[palabra] = word_count.get(palabra, 0) + 1

# Escribimos los resultados en el archivo
with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    out.write("Palabra | Conteo\n")
    out.write("----------------\n")

    for palabra, conteo in word_count.items():
        out.write(f"{palabra} | {conteo}\n")

# Imprimimos los resultados en pantalla
print("Palabra | Conteo")
print("----------------")

for palabra, conteo in word_count.items():
    print(f"{palabra} | {conteo}")

print("\nResultados escritos exitosamente en WordCountResults.txt\n")
