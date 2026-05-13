a=int(input("Ingrese cantidad de articulos comprados: "))
if a>12:
    print("El descuento es del 15%")
elif 6 <= a <= 12:
    print("El descuento es del 5%")
else:
    print("No hay descuento")