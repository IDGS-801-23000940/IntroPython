"""
Practica 4 
Pedir al usuario que ingrese 20 numeros, repetidos y sin repetir, los alamacene en una lista y luego muestre la lista ordenada de menor a mayor, tambine nos diga cuantos son repetidos y cuantas veces se repitieron, seperalas entre pares e impares.
"""


numeros = []

for i in range(20):
    numeros.append(int(input(f"Ingrese el número {i + 1}: ")))

numeros.sort()

pares = []
impares = []
repetidos = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

    if numeros.count(n) > 1 and n not in repetidos:
        repetidos.append(n)

print("\nLista ordenada:")
print(numeros)

print("\nNúmeros repetidos y cuántas veces se repiten:")
for n in repetidos:
    print(f"{n} se repite {numeros.count(n)} veces")

print("\nCantidad de números repetidos:")
print(len(repetidos))

print("\nNúmeros pares:")
print(pares)

print("\nNúmeros impares:")
print(impares)
