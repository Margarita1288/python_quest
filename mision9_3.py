class Heroe:
    def __init__(self, nombre, reino, vida):
        self.nombre = nombre
        self.reino = reino
        self.vida = vida
        self.vida_maxima = vida  

    def recibir_dano(self, cantidad):
        self.vida -= cantidad
        if self.vida < 0:
            self.vida = 0
        print(f"💥 ¡{self.nombre} recibió {cantidad} de daño! Vida restante: {self.vida} HP")

    def curar(self, cantidad):
        self.vida += cantidad
        if self.vida > self.vida_maxima:
            self.vida = self.vida_maxima
        print(f"✨ ¡{self.nombre} se ha curado! Vida: {self.vida}/{self.vida_maxima} HP")

    def atacar(self, enemigo, dano):
        print(f"⚔️ {self.nombre} ataca a {enemigo.nombre} infligiendo {dano} de daño.")
        enemigo.recibir_dano(dano)

heroe1 = Heroe("Mario", "Mushroom Kingdom", 100)
heroe2 = Heroe("Bowser", "Dark Lands", 150)

heroe1.atacar(heroe2, 20)
print("-" * 40)

heroe1.recibir_dano(40)
heroe1.curar(50)  