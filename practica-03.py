"""
Práctica 3
Imprimir la tabla de multiplicar del número x utilizando un ciclo for
"""

number = int(input("Ingresa un número: "))

for x in range(1, 11):
    resultado = number * x
    print(number, "x", x, "=", resultado)
