#Creando un diccionario
persona={
    "Nombre":"Joshua",
    "Edad":15,
    "Profecion":"Programadores",
    "Estudiante":True
}
print(persona)
#Accediendoun a un valor en especifico
print(persona["Edad"])
#Se puede usar el metodo get()
#Es util porque no marca error si el valor no existe 
print(persona.get("Nombre"))
#Modificar un valor existente
persona["Profecion"]
print(persona["Profecion"])
#Agregar un par(clave:valor)
persona["Ciudad"]="San Pepe Ranch"
print(persona)
#Recorrer un diccionario con un bucle
