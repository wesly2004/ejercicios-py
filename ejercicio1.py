#programa que toma tres notas de un estudiante y diga la nota final de curso.
#teniendo en cuenta que la primera nota y la segunda vale el 30% la nota final. la tercera el 40%.

def calculo_nota(n1, n2, n3):
    return (n1*0.3) + (n2*0.3) + (n3*0.4)


n1 = float(input("Ingrese la primera nota: "))
n2 = float(input("Ingrese la segunda nota: "))
n3 = float(input("Ingrese la tercera nota: "))

nota_final = calculo_nota(n1, n2, n3)
print(f"La nota final del curso es: {round(nota_final, 2)}")

