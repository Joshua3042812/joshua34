promedio=float(input("Ingresa el promedio"))
#El promedio ingresado es 6
if promedio<=0:
    print("Tu promedio no es valido")
elif promedio>=4:
    print("Tu promedio es muy bajo")
elif promedio>4 and promedio<=6:
    print("Tu promedio es muy bajo")
elif promedio>7 and promedio<=9:
    print("Tu promedio es bueno")
elif promedio>9 and promedio<=10:
    print("Tu promedio es excelente")
