"""
Crear un programa que tenga un menú con las siguientes opciones:
1. Suma
2. Resta
3. Multiplicación
4. División
5. Salir
"""

def suma():
    return "1. Suma"

def resta():
    return "2. Resta"

def multiplicacion():
    return "3. Multiplicación"

def division():
    return "4. División"

def salir():
    return "5. Salir"

def menu():
    print(suma())
    print(resta())
    print(multiplicacion())
    print(division())
    print(salir())

menu()
