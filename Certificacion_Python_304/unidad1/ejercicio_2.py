try:
    alumnos=["Angel","Danna","Alma","Gorge","Aron"]
    print(alumnos[1])
    print(alumnos[3])
    calificaciones=["8","9","7","6","8"]
    print("Danna", calificaciones[1])
    print("Gorge", calificaciones[3])
except ValueError:
    print("mostrar indices impares")