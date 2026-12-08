for texto in ("12", "doce"):
    print(f"Entrada: {texto}")
    try:
        numero = int(texto)
        print(f"Convertido: {numero}")
    except ValueError:
        print("No se pudo covertir")
    print("Fin del intento")
    