import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 6")

dias = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
n_mes = [
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
]

while True:
    mes = int(input("Ingrese el número de mes (1 al 12): "))
    if 1 <= mes <= 12:
        break
    else:
        print("Mes incorrecto. Ingrese un número del 1 al 12.")

print(f"El mes de {n_mes[mes-1]} tiene {dias[mes-1]} días.")
