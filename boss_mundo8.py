def ver_record():
    print("\n--- CONSULTANDO RÉCORD ACTUAL 📜 ---")
    try:
        with open("record.txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            print(contenido)
    except FileNotFoundError:
        print("⚠️ No hay récord registrado aún. ¡Sé el primero en guardar uno!")

def guardar_record():
    print("\n--- GUARDAR NUEVO RÉCORD 💾 ---")
    jugador = input("Ingresa el nombre del jugador: ")
    
    while True:
        try:
            puntuacion = int(input("Ingresa la puntuación obtenida: "))
            break  # Salimos del bucle si se ingresa un entero válido
        except ValueError:
            print("❌ Error: ¡Debes ingresar una puntuación numérica válida!")
            
    with open("record.txt", "w", encoding="utf-8") as archivo:
        archivo.write(f"Jugador: {jugador}\n")
        archivo.write(f"Puntuación Máxima: {puntuacion}\n")
        
    print(f"✨ ¡Récord de {jugador} guardado exitosamente!")

while True:
    print("\n=== CENTRO DE CONTROL DE RÉCORDS 🏆 ===")
    print("1. Ver récord actual")
    print("2. Guardar nuevo récord")
    print("3. Salir")
    
    opcion = input("Selecciona una opción (1-3): ")
    
    if opcion == "1":
        ver_record()
    elif opcion == "2":
        guardar_record()
    elif opcion == "3":
        print("👋 ¡Gracias por usar el sistema de récords! ¡Hasta la próxima!")
        break
    else:
        print("⚠️ Opción no válida, por favor elige 1, 2 o 3.")