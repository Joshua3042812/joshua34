#Joshua Denzel Castañeda Ontiveros
def promedio(num1,num2,num3):
    resultado = (num1 + num2 + num3) / 3
    if resultado > 10:
        raise ValueError("El promedio no debe se ser mayor a 10")
    return resultado
num1 = float(input("Ingresa el primer numero: "))
num2 = float(input("Ingresa el segundo numero: "))
num3 = float(input("Ingresa el terser numero: "))
print("El promedio es:", promedio(num1, num2, num3))