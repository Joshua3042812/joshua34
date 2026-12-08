cadena1='Hola'
cadena2='Mundo'
multilinea="""Esto es una cadena
de varias lineas"""
print(cadena1 + cadena2)
#Cadenas y repeticion
eco="ja"*3
print(eco)
#Cambiar una cadena de minuscula a mayuscula
tu_nombre='Joshua'
print(tu_nombre.upper())
#Cambiar una cadena de mayuscula a minuscula
print(tu_nombre.lower())
#Remplazar texto en una cadena
frase="Me gusta programacion"
print(frase.replace("programacion","filosofia"))
#Formato de cadena (F-String)
edad=15
nombre='Joshua'
mensaje=f"Hola,me llamo\n{nombre}\ny tengo\n{edad}\naños"
print(mensaje)
#Contrato los caracteres de una cadema
texto= "¡Felicidades por aun continuar en el CECY!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#Comprobar si un texto contiene una palabra
oracion="Aprender python es divertido"
if "java" in oracion:
    print("Encontrado")
else:
    print("No esta")
    #Validar contenido de una cadena
    nlista="11111"
    print(nlista.isalpha())
    print(nlista.isdigit())
    