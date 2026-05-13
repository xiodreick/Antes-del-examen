a=27
b=int(input("Adivina el numero secreto: "))
if b==a:
    print("Felicidades, has adivinado el numero secreto")   
elif b<a:
        print("el numero es muy bajo")
elif b>a:
        print("el numero es muy alto")