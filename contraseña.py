#programa que compruebe si una contraseña es segura o no.
#contraseña segura
#-tener al menos 8 caracteres
#-tener al menos una letra mayuscula
#-tener al menos un numero.


def contrasena_segura(password):
    if len (password) < 8:
        return False
    
    have_upper = False
    have_number = False

    for char in password:
        if char.isupper():
            have_upper = True
        if char.isdigit():
            have_number = True

    return have_upper and have_number == True

contrasena = input("Ingrese una contraseña: ")
if contrasena_segura(contrasena):
    print("La contraseña es segura.")
else:
    print("La contraseña no es segura.")
            
