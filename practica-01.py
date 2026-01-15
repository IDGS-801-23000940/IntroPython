"""
Operación de multiplicación de a x b utilizando sumas
a = 3
b = 4
Salida: 3 + 3 + 3 + 3 = 12
"""

a = 3
b = 4
x = 0
resultado = 0
temp = ""

while x < b:
    resultado += a
    temp += str(a)
    if x < b - 1:
        temp += " + "
    x += 1

print(temp, "=", resultado)
