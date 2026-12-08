def mostrar_temperatura(texto):
    try:
        grado = float(texto)
    except ValueError:
        print("Temperatura invalida")
    else:
        print(f"Temperatura: {grado:.1f} °C")

mostrar_temperatura("22.5")
mostrar_temperatura("frio")
