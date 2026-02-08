"""
Este archivo recibe un archivo input con una lista de números separados por comas
y convierte cada número a binario y hexadecimal, escribiendo los resultados en
un archivo llamado ConvertionResults.txt.
"""

import sys

# Nombres de los archivos
INPUT_FILE = "FileWithData.txt"
OUTPUT_FILE = "ConvertionResults.txt"

# Leemos los números del archivo
try:
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        raise ValueError("El archivo está vacío")

    divisiones = content.split(",")
    numeros = []

    for division in divisiones:
        division = division.strip()  # Quitamos espacios en blanco
        numeros.append(int(float(division)))

except FileNotFoundError:
    print("No se encontró el archivo")
    sys.exit(1)

except ValueError:
    print("El archivo debe contener una lista de números separados por comas")
    sys.exit(1)

# Convertimos los números
binarios = []
hexadecimales = []

for num in numeros:
    binarios.append(bin(num))
    hexadecimales.append(hex(num))

# Escribimos los resultados en el archivo
with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    out.write("Números\n")
    out.write("--------------------------------\n")

    for num in numeros:
        out.write(f"{num}")
    out.write("\n")

    out.write("Binarios")
    out.write("--------------------------------")

    for binario in binarios:
        out.write(f"{binario}")
    out.write("\n")

    out.write("Hexadecimales")
    out.write("--------------------------------")

    for exa in hexadecimales:
        out.write(f"{exa}")
    out.write("\n")

print("Números\n")
print("--------------------------------\n")

for num in numeros:
    print(f"{num}")
print("\n")

print("Binarios")
print("--------------------------------")

for binario in binarios:
    print(f"{binario}")
print("\n")

print("Hexadecimales")
print("--------------------------------")

for exa in hexadecimales:
    print(f"{exa}")
print("\n")



print("\nConversiones escritas en ConvertionResults.txt\n")
