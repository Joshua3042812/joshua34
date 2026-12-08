"""Intentar eliminar un archivo y avisa si el archico existe"""
import os
try:
    #Busca el archivo en la carpeta de trabajo
    #he intenta eiminarlo
    os.remove("borrador.txt")
except FileExistsError:
    print("El archivo ya no existe")