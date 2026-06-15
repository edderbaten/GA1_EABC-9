import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 9")

temperaturas = []

# Recorrido para rellenar los 5 días
for indice in range(1, 6):
    print(f"\nDía {indice}:")
    maxima = int(input("Temperatura máxima: "))
    minima = int(input("Temperatura mínima: "))
    temperaturas.append([maxima, minima])

print("\n--- Temperatura media ---")
for indice, temp in enumerate(temperaturas, start=1):
    media = sum(temp) / len(temp)
    print(f"Día {indice}, temperatura media: {media}°C")

# Encontrar la temperatura mínima global dentro de las mínimas ingresadas
temp_min = temperaturas[0][1]
for temp in temperaturas:
    if temp[1] < temp_min:
        temp_min = temp[1]

print(f"\nLa temperatura mínima más baja registrada fue: {temp_min}°C")

# Buscar coincidencias de una temperatura máxima ingresada
buscar_max = int(input("\nIngrese una temperatura máxima para buscar coincidencias: "))
coincidencia = False
for indice, temp in enumerate(temperaturas, start=1):
    if temp[0] == buscar_max:
        print(f"La temperatura máxima coincide con el Día {indice}")
        coincidencia = True

if not coincidencia:
    print(
        "No existe ningún día cuya temperatura máxima coincida con el valor ingresado."
    )
