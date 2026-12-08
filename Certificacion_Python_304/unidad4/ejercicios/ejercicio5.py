texto = input("Numero entero:")
try:
    numero=int(texto)
except ValueError:
    print("El dato no es entero")
else:
    print(f"El dobre es {numero*2}")