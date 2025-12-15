#programa que calcula el IVA de una compra, siendo el IVA del 19% sobre el valor de la compra.

def calculo_IVA(precio):
    IVA = precio * 0.19
    return precio + IVA

preciocompra = float(input("Ingrese el valor de la compra: "))
IVA = calculo_IVA(preciocompra)
print(f"El valor total de la compra es: {preciocompra}")
print(f"El valor de la compra con IVA es: {IVA}")
