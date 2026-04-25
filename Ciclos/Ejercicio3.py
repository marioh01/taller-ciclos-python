# Ejercicio 3 – Tabla de multiplicar
# Pide un número y muestra su tabla del 1 al 10

numero = int(input("Ingresa un número: "))

for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")