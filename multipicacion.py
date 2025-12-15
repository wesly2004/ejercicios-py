# Programa que calcule la tabla de multiplicar de un número ingresado por el usuario.

def tabla_multiplicar(numero):
    for i in range(1, 13):
        print(f"{numero} * {i} = {numero * i}")

x = int(input("Ingrese un numero entero: "))
tabla_multiplicar(x)
