import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 8")

nombres = []
edades = []

while True:
    nombre = input("Ingrese el nombre del alumno (* para terminar): ")
    if nombre == "*":
        break
    edad = int(input("Ingrese la edad del alumno: "))
    nombres.append(nombre)
    edades.append(edad)

if len(edades) > 0:
    print("\nAlumnos mayores de edad:")
    for nombre, edad in zip(nombres, edades):
        if edad >= 18:
            print(f"- {nombre} ({edad} años)")

    print("\nAlumnos menores de edad:")
    for nombre, edad in zip(nombres, edades):
        if edad < 18:
            print(f"- {nombre} ({edad} años)")
else:
    print("No se ingresaron alumnos.")
