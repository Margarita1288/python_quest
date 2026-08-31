class Mascota:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        self.hambre = 50
        self.energia = 50

    def alimentar(self):
      
        self.hambre -= 20
        if self.hambre < 0:
            self.hambre = 0

        self.energia += 5
        if self.energia > 100:
            self.energia = 100

        print(f" ¡Le diste de comer a {self.nombre}! Hambre reducida y energía aumentada.")

    def jugar(self):
    
        if self.energia <= 10:
            print(f"{self.nombre} está muy cansada para jugar. ¡Necesita descansar o comer!")
        else:
         
            self.hambre += 15
            if self.hambre > 100:
                self.hambre = 100

            self.energia -= 15
            if self.energia < 0:
                self.energia = 0

            print(f"⚽ ¡Jugaste con {self.nombre}! Se divirtió mucho pero gastó energía.")

    def ver_estado(self):
        print(f"\n--- ESTADO DE {self.nombre.upper()} ---")
        print(f"🐾 Especie: {self.especie}")
        print(f"🍗 Hambre: {self.hambre}/100")
        print(f"⚡ Energía: {self.energia}/100")
        print("-" * 25)


print("=== BIENVENIDO AL ADOPTADOR DE MASCOTAS VIRTUALES 🐾 ===")
nombre_input = input("Ingresa el nombre de tu mascota: ")
especie_input = input("Ingresa la especie de tu mascota (ej. Yoshi, Kirby, Dragón): ")

mi_mascota = Mascota(nombre_input, especie_input)
print(f"\n ¡Felicidades! Has adoptado a {mi_mascota.nombre} el {mi_mascota.especie}.")

while True:
    print("\n--- MENÚ DE INTERACCIÓN ---")
    print("1. Alimentar a la mascota ")
    print("2. Jugar con la mascota ")
    print("3. Ver estado ")
    print("4. Salir ")

    opcion = input("Selecciona una opción (1-4): ")

    if opcion == "1":
        mi_mascota.alimentar()
    elif opcion == "2":
        mi_mascota.jugar()
    elif opcion == "3":
        mi_mascota.ver_estado()
    elif opcion == "4":
        print(f"\n ¡Hasta luego! {mi_mascota.nombre} te estará esperando.")
        break
    else:
        print(" Opción no válida. Por favor, selecciona un número del 1 al 4.")