def recibir_dano(vida_actual, dano):
    nueva_vida = vida_actual - dano
    if nueva_vida < 0:
        nueva_vida = 0
    return nueva_vida

def curar(vida_actual, pocion):
    nueva_vida = vida_actual + pocion
    return nueva_vida

def mostrar_estado(personaje, vida):
    print(f"Heroe: {personaje} | Vida actual: {vida} ❤️")
    if vida == 0:
        print(f"¡{personaje} ha sido derrotado! 💀")

heroe = "Mario"
vida = 100
mostrar_estado(heroe, vida)
print("-" * 35)

vida = recibir_dano(vida, 40)
mostrar_estado(heroe, vida)
print("-" * 35)

vida = curar(vida, 25)
mostrar_estado(heroe, vida)
print("-" * 35)

vida = recibir_dano(vida, 90)
mostrar_estado(heroe, vida)