import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 2")

lista1 = []
# Solicitar 5 cadenas por teclado
for indice in range(1, 6):
    lista1.append(input(f"Ingrese la cadena {indice}: "))

# Invertir e imprimir los elementos
lista2 = lista1[::-1]
print("\nCadenas en orden inverso:")
for cadena in lista2:
    print(cadena)
