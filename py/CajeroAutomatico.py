a=float(input("ingrese cuanto dinero tiene en su cuenta: "))
b=float(input("ingrese cuanto dinero desea retirar: "))
if a>=b:
    dinero_restante=a-b
    print("retiro exitoso, su dinero restante es: ",f"${dinero_restante:.2f}")
else:
    print("no tiene suficiente dinero en su cuenta para realizar el retiro")