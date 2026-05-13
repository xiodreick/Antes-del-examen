a=float(input("ingrese su altura en metros: "))
b=float(input("ingrese su peso en kilogramos: "))
imc=b/(a**2)
if imc>25:
    print("usted tiene sobrepeso")
