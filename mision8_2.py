with open("guardado.txt", "r", encoding="utf-8") as archivo:
    datos_guardados = archivo.read()

print("=== CARGANDO DATOS DE LA PARTIDA 💾 ===")
print(datos_guardados)