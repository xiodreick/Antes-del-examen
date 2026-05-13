a=int(input("ingrese año actual: "))
b=int(input("ingrese año de fin de carrera: "))
diferencia=b-a
if diferencia == 1:
    print("casi terminas")
elif diferencia > 1:
    print("años restantes: ", diferencia)