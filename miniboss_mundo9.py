class Heroe:
    def __init__(self, nombre, reino, vida):
        self.nombre = nombre
        self.reino = reino
        self.vida = vida
        self.inventario = []  

    def agregar_item(self, item):
        self.inventario.append(item)
        print(f"🎒 {self.nombre} ha recogido: [{item}]")

    def usar_item(self, item):
        if item in self.inventario:
            self.inventario.remove(item)
            print(f"✨ {self.nombre} ha usado [{item}].")
        else:
            print(f"⚠️ {self.nombre} no tiene [{item}] en su inventario.")

    def mostrar_inventario(self):
        print(f"\n--- Inventario de {self.nombre} ---")
        if len(self.inventario) == 0:
            print("🪹 El inventario está vacío.")
        else:
            for item in self.inventario:
                print(f" - {item}")
        print("-" * 30)

jugador = Heroe("Stephany", "Mushroom Kingdom", 100)

jugador.agregar_item("Super Champiñón 🍄")
jugador.agregar_item("Flor de Fuego 🔥")
jugador.agregar_item("Estrella de Invisibilidad ⭐")

jugador.mostrar_inventario()

jugador.usar_item("Flor de Fuego 🔥")

jugador.usar_item("Caparazón Azul 🐢")

jugador.mostrar_inventario()