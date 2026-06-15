import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 7")

lista1 = []
lista2 = []
lista3 = []

print("--- Ingreso de datos para el sector 1 ---")
for indice in range(1, 6):
    lista1.append(int(input(f"Ingrese el elemento {indice} del vector 1: ")))

print("\n--- Ingreso de datos para el sector 2 ---")
for indice in range(1, 6):
    lista2.append(int(input(f"Ingrese el elemento {indice} del vector 2: ")))

# Calcular la suma vector por vector
for i in range(5):
    lista3.append(lista1[i] + lista2[i])

print("\nEl resultado de la suma de los vectores es:")
for numero in lista3:
    print(numero, end=" ")
print()
