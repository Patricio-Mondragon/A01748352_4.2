"""
Este archivo recibe un archivo Input con una lista de numeros divididos por
 una coma y escribe ciertas estadisticas en un archivo llamado 
SatisticsResults.txt

Las estadisticas son:
- mean
- mode
- variance
- standard deviation
- median
"""


import sys

# Nombres de los archivos
INPUT_FILE = "FileWithData.txt"
OUTPUT_FILE = "StatisticsResults.txt"

# Leemos los numeros del archivo
try:
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        raise ValueError("El archivo esta vacío")

    divisiones = content.split(",")
    numeros = []

    for division in divisiones:
        division = division.strip()  #Quitamos los espacios en blanco
        numeros.append(float(division))

    if len(numeros) < 2:
        raise ValueError("Se requieren al menos 2 numeros")

except FileNotFoundError:
    print("Noo se encontroó el archivo")
    sys.exit(1)

except ValueError:
    print("El archivo debe de ser una lista de numeros separados por comas")
    sys.exit(1)

# Numero de elementos
N = len(numeros)

# Mean
mean = sum(numeros) / N

# Median
sorted_numeros = sorted(numeros)
if N % 2 == 0:
    median = (sorted_numeros[N // 2 - 1] + sorted_numeros[N // 2]) / 2
else:
    median = sorted_numeros[N // 2]

# Mode
frequencia = {}
for num in numeros:
    frequencia[num] = frequencia.get(num, 0) + 1

max_freq = max(frequencia.values())
modes = [key for key, value in frequencia.items() if value == max_freq]
mode = modes[0]  # first mode if multiple

# Variance
variance = sum((x - mean) ** 2 for x in numeros) / (N - 1)

# Desviación Estandard
std_dev = variance ** 0.5

# Imprimir resultados en pantalla y en archivo
with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    out.write(f"Mean: {mean}\n")
    out.write(f"Median: {median}\n")
    out.write(f"Mode: {mode}\n")
    out.write(f"Variance: {variance}\n")
    out.write(f"Standard Deviation: {std_dev}\n")

print(f"Mean: {mean}\n")
print(f"Median: {median}\n")
print(f"Mode: {mode}\n")
print(f"Variance: {variance}\n")
print(f"Standard Deviation: {std_dev}\n")


print("Statistics successfully written to StatisticsResults.txt\n")
