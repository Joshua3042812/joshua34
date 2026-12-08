def crear_archivo():
    try:
        with open ("datos.txt","x", encoding="utf-8") as archivo:
            archivo.write(input("Ingresa el nombre:\n"))
            archivo.write(input("Ingresa el grupo\n"))
            archivo.write(input("Ingresa tu promedio"))
            print("Archivo creado")
    except FileExistsError:
        print("El archivo ya existe")
def leer_archivo():
    with open("datos.txt", "r", encoding="utf-8") as archivo:
        primera = archivo.readline()
        print("Primera linea:", repr(primera))
        resto = archivo.read()
        print("Texto restante:", repr(resto))
        print("Lectura al final:", repr(archivo.readline()))
        archivo.seek(0)
        for linea in archivo:
            print(linea.rstrip("\n"))
print("1.Crear archuvo")
print("2.Leer archivo")
opcion=int(input("Introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()
if opcion != 1 or 2:
    print("ese alchivo no existe")
elif opcion == 1:
    u()
else:
    l()