a,b,c=int(input("Ingrese el valor del primer lado: ")),int(input("Ingrese el valor del segundo lado: ")),int(input("Ingrese el valor del tercer lado: "))
if a+b>c and a+c>b and b+c>a:
    print("Los lados ingresados forman un triangulo")
else:
    print("Los lados ingresados no forman un triangulo")
    