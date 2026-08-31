class Heroe:
    def __init__(self, nombre, reino, vida):
        self.nombre = nombre
        self.reino = reino
        self.vida = vida

    def recibir_dano(self, cantidad):
        self.vida -= cantidad
        print(f"💥 ¡{self.nombre} recibió {cantidad} de daño! Vida restante: {self.vida} HP")

    def esta_vivo(self):
        return self.vida > 0

heroe1 = Heroe("Mario", "Mushroom Kingdom", 100)

heroe1.recibir_dano(30)

print(f"¿{heroe1.nombre} sigue con vida?: {heroe1.esta_vivo()} 🟢")