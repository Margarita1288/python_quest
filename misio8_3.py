try:
    with open("partida_inexistente.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        print(contenido)

except FileNotFoundError:
    print("⚠️ No se encontró la partida guardada. ¡Crea una nueva!")