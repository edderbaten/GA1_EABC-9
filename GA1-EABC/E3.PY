import pyfiglet
from colorama import init, Fore, Style

init()
titulo = pyfiglet.figlet_format("edder baten")
print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA + "")
print("Ejercicio 3")

notas = []
for indice in range(1, 6):
    while True:
        nota = int(input(f"Ingrese la nota {indice} (0-100): "))
        if 0 <= nota <= 100:
            notas.append(nota)
            break
        else:
            print("Nota inválida. Debe estar entre 0 y 100.")

print("\nNotas ingresadas: ", end="")
for nota in notas:
    print(nota, end=" ")
print()

print("Nota media:", sum(notas) / len(notas))
print("Nota más alta:", max(notas))
print("Nota más baja:", min(notas))
