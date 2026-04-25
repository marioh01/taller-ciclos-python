# Ejercicio 4 – Promedio del estudiante

materias = int(input("¿Cuántas materias tienes? "))
suma = 0

for i in range(1, materias + 1):
    nota = float(input(f"Nota de la materia {i}: "))
    suma += nota

promedio = suma / materias

print("---------------------------")
print(f"Promedio final: {promedio}")

if promedio >= 3.0:
    print("¡Felicitaciones, ganaste!")
else:
    print("Lo sentimos, perdiste.")