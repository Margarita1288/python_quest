monedas = int(input("¿Cuántas monedas has reunido?: "))

if monedas >= 100:
    print("¡Rango: Maestro Coleccionista! 👑")
elif monedas >= 50:
    print("¡Rango: Explorador Avanzado! 🎒")
elif monedas >= 10:
    print("¡Rango: Principiante! 🌱")
else:
    print("¡Sigue reuniendo monedas! ")