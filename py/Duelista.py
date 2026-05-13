a=int(input("ingrese nivel de experiencia del jugador 1 : "))
b=int(input("ingrese nivel de experiencia del jugador 2 : "))
if a > b:
    print("El jugador 1 tiene el nivel más alto.")
elif b > a:
    print("El jugador 2 tiene el nivel más alto.")
else:
    print("Ambos jugadores tienen el mismo nivel de experiencia.") 