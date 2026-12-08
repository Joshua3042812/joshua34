tabla = [
    ["Nombre","Edad","Calificacion"],
    ["Joshua",15,8.0],
    ["Angel",16,8.0],
    ["Danna",16,9.0],
    ["Jorge",16,6.0],
    ["Alma",16,9.0],
    ["Santiago",17,7.0],
    ["Angela",16,9.0],
    ["Fatima",16,9.0],
    ["Aron",17,7.0]
]
nombre=input("Introduce un nombre")
filas=len(tabla)
columnas=len(tabla[0])
for i in range(filas):
    for j in range(columnas):
        if tabla[i][j]==nombre:
            print(f"Nombre encontrado en la posicion [{i}][{j}]")
            print(f"Edad{tabla[i]}{[j]}")
            print(f"Calificacion {tabla[i]}{[j]}")