def preparar_batalla(personaje, energia):
    if energia >= 50:
        return f"¡{personaje} está listo para la batalla con {energia} de energía! ⚔️"
    else:
        return f"¡{personaje} necesita descansar! Solo tiene {energia} de energía 💤"

estado1 = preparar_batalla("Mario", 80)
print(estado1)

estado2 = preparar_batalla("Luigi", 30)
print(estado2)