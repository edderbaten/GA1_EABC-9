import random
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 5")

lista = []
for indice in range(1, 11):
    lista.append(random.randint(1, 10))

# Ordenar de menor a mayor
lista.sort()

print("Vector ordenado:")
for numero in lista:
    print(numero, end=" ")
print()
