#Creando una matriz
letras=[
    ["A","B","C"],
    ["D","E","F"],
    ["G","H","I"],
    ["J","K","L"],
    ["M","N","O"],
    ["P","Q","R"],
    ["S","T","U"],
    ["V","Y","Z"]
]
#Obtener el numero de filas
#Obteniendo el numero de columnas
#Ciclo externo para los indices de las filas(i)
for i in range(0,8):
    #Ciclo interno para los indices de las columnas(j)
    for j in range(0,3):
        print(f"[{i}] [{j}]= {letras[i][j]}")