a=input("ingrese una nueva contraseña: ")
if len(a)>=10:
    print("contraseña valida")
else:
    carcacter_necesario=10-len(a)
    print("contraseña invalida, le faltan",carcacter_necesario," caracteres para ser valida")
    
