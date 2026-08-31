class Heroe:
    def __init__(self, nombre, reino, vida):
        self.nombre = nombre
        self.reino = reino
        self.vida = vida

heroe1 = Heroe("Mario", "Mushroom Kingdom", 100)
heroe2 = Heroe("Luigi", "Mushroom Kingdom", 90)

print(f"Héroe 1: {heroe1.nombre} del reino {heroe1.reino} con {heroe1.vida} HP ")
print(f"Héroe 2: {heroe2.nombre} del reino {heroe2.reino} con {heroe2.vida} HP ")