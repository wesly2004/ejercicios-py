#programa que calcule el nuevo salario de un tranbajador si obtubo un uncremento del x%


def calculo_incrmento(salario, x):
    nuevoSalario = (salario + (salario * x/100))
    return nuevoSalario


salario = float(input("Ingrese el salario actual: "))
incremento = float(input("Ingrese el incremento: "))
nuevo_salario = calculo_incrmento(salario, incremento)
print(f"El nuevo salario es: {nuevo_salario}")
