import random
import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print(" 👻 Ejercicio 1")

lista = []
for indice in range(1, 11):
    lista.append(random.randint(1, 10))

for numero in lista:
    print(f"Número: {numero}, Cuadrado: {numero**2}, Cubo: {numero**3}")
