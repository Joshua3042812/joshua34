def resumir_calificaciones(calificaciones):
    calificacion1=float("Ingresa la primer calificacion:")
    calificacion2=float("Ingresa la segumda calificacion:")
    calificacion3=float("Ingresa la tersera calificacion:")
    calificacion4=float("Ingresa la cuarta calificacion:")
    promedio=sum(calificaciones)/ len(calificaciones)
    return calificacion1,calificacion2,calificacion3,calificacion4,promedio
calificacion1,calificacion2,calificacion3,calificacion4=resumir_calificaciones(float([8.0,9.0,10.0,8.0]))
print(calificacion1,calificacion2,calificacion3,calificacion4)/4