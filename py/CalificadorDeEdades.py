a=int(input("ingrese edad: "))
if 0<=a<=12:
    print("niño")
elif 13<=a<=17:
    print("adolescente")
elif 18<=a<=64:
    print("adulto")
else:
    print("adulto mayor")