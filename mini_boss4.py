# Mini Boss 4: Sistema de Clasificación e Inspección del Castillo de Bowser

# Entrada de datos del jugador
nombre = input("Ingresa tu nombre de jugador: ")
nivel = int(input("¿Cuál es tu nivel de experiencia?: "))
tiene_llave = input("¿Tienes la Llave Dorada? (si/no): ")

# Resumen del expediente usando f-strings
print("\n==========================================")
print("      INSPECCIÓN DEL CASTILLO DE BOWSER 🏰 ")
print("==========================================")
print(f"Aventurero: {nombre}")
print(f"Nivel: {nivel}")
print(f"Llave Dorada: {tiene_llave}")
print("------------------------------------------")

# Estructura lógica de acceso
if nivel >= 50 and tiene_llave == "si":
    print("¡Acceso total concedido! Entras como Campeón Supremo 🏆")
elif nivel >= 20 or tiene_llave == "si":
    print("Acceso concedido al Castillo en modo Explorador 🏰")
else:
    print("Acceso denegado 🚫 Necesitas más nivel o la Llave Dorada.")

print("==========================================")