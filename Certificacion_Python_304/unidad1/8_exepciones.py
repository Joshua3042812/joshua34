#Ejemplo 1 sin manejo de exepsiones
try:
    numero1=float(input("Ingresa la primer numero"))
    numero2=float(input("Ingresa la sugundo numero"))
    resultado=numero1/numero2
    print(resultado)
except ZeroDivisionError:
    print("Error:No se puede dividir entre cero")
except ValueError:
    print("Error:No se puede ingresar una letra")