import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 4")

lista = []
while True:
    numero = int(input("Introduce un número en la lista (negativo para salir): "))
    if numero < 0:
        break
    lista.append(numero)

print("\nElementos introducidos:")
for numero in lista:
    print(numero, end=" ")
print()
