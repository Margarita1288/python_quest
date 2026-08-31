def calcular_xp(enemigos_derrotados):
    total_xp = enemigos_derrotados * 50
    return total_xp

mis_xp = calcular_xp(4)

print(f"¡Ganaste {mis_xp} puntos de XP en la batalla! ")