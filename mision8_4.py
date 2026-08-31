while True:
    try:
        fuerza = int(input("Ingresa tus puntos de ataque: "))
        print(f"¡Puntos de ataque configurados en {fuerza}! ⚔️")
        break 
    except ValueError:
        print("⚠️ Error: ¡Debes ingresar solo números enteros!")