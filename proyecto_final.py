import json
import os


class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def actualizar_stock(self, cantidad: int):
        """Aumenta o reduce el stock del producto."""
        if self.stock + cantidad < 0:
            print(f"⚠️ No hay suficiente stock de '{self.nombre}'.")
        else:
            self.stock += cantidad

    def a_diccionario(self) -> dict:
        """Convierte el objeto Producto a un diccionario para guardarlo en JSON."""
        return {
            "nombre": self.nombre,
            "precio": self.precio,
            "stock": self.stock
        }

    @classmethod
    def desde_diccionario(cls, datos: dict):
        """Crea una instancia de Producto a partir de un diccionario."""
        return cls(datos["nombre"], datos["precio"], datos["stock"])

    def __str__(self):
        return f"📦 {self.nombre:<18} | Precio: ${self.precio:>6.2f} | Stock: {self.stock:>3} uds."


class Tienda:
    def __init__(self, nombre: str, archivo_db: str = "inventario.json"):
        self.nombre = nombre
        self.archivo_db = archivo_db
        self.inventario: list[Producto] = []
        self.cargar_inventario()

    def agregar_producto(self, producto: Producto):
        """Añade un objeto Producto al inventario de la tienda."""
        self.inventario.append(producto)

    def mostrar_catalogo(self):
        """Imprime el catálogo numerado de productos disponibles."""
        print(f"\n🏰 Catálogo de {self.nombre} 🏰")
        print("-" * 55)
        if not self.inventario:
            print("El inventario está vacío actualmente.")
        else:
            for i, producto in enumerate(self.inventario, 1):
                print(f"[{i}] {producto}")
        print("-" * 55)

    def guardar_inventario(self):
        """Guarda la lista de productos en un archivo de texto en formato JSON con try-except."""
        try:
            datos = [prod.a_diccionario() for prod in self.inventario]
            with open(self.archivo_db, "w", encoding="utf-8") as file:
                json.dump(datos, file, ensure_ascii=False, indent=4)
            print(f"💾 Inventario guardado con éxito en '{self.archivo_db}'.")
        except Exception as e:
            print(f"❌ Error al guardar el inventario: {e}")

    def cargar_inventario(self):
        """Carga el inventario desde el archivo JSON si existe. Si no, crea un catálogo base."""
        if not os.path.exists(self.archivo_db):
            # Si el archivo no existe, creamos un catálogo inicial predeterminado
            self.inventario = [
                Producto("Poción Vida", 25.0, 10),
                Producto("Espada de Hierro", 150.0, 3),
                Producto("Escudo de Roble", 80.0, 5),
                Producto("Elixir Mágico", 50.0, 8)
            ]
            self.guardar_inventario()
            return

        try:
            with open(self.archivo_db, "r", encoding="utf-8") as file:
                datos = json.load(file)
                self.inventario = [Producto.desde_diccionario(item) for item in datos]
            print(f"📂 Inventario cargado correctamente desde '{self.archivo_db}'.")
        except (json.JSONDecodeError, Exception) as e:
            print(f"⚠️ Error al leer '{self.archivo_db}' ({e}). Cargando productos predeterminados.")
            self.inventario = [
                Producto("Poción Vida", 25.0, 10),
                Producto("Espada de Hierro", 150.0, 3)
            ]


class Jugador:
    def __init__(self, nombre: str, oro: float = 500.0):
        self.nombre = nombre
        self.oro = oro
        self.inventario_personal: list[dict] = []

    def comprar_producto(self, producto: Producto, cantidad: int):
        """Procesa la compra con validación de oro, stock y cantidades válidas."""
        if cantidad <= 0:
            print("❌ Debes ingresar una cantidad mayor a 0.")
            return

        costo_total = producto.precio * cantidad

        if producto.stock < cantidad:
            print(f"❌ Compra fallida: La tienda solo tiene {producto.stock} unidades de '{producto.nombre}'.")
            return

        if self.oro < costo_total:
            print(f"❌ Compra fallida: Oro insuficiente. Cuesta ${costo_total:.2f} y posees ${self.oro:.2f}.")
            return

        self.oro -= costo_total
        producto.actualizar_stock(-cantidad)

        encontrado = False
        for item in self.inventario_personal:
            if item["producto"].nombre == producto.nombre:
                item["cantidad"] += cantidad
                encontrado = True
                break

        if not encontrado:
            self.inventario_personal.append({"producto": producto, "cantidad": cantidad})

        print(f"✨ ¡Éxito! Has comprado {cantidad}x '{producto.nombre}' por ${costo_total:.2f} de oro.")

    def mostrar_perfil(self):
        """Muestra la información del héroe y el contenido de su mochila."""
        print(f"\n👤 Perfil del Jugador: {self.nombre}")
        print(f"💰 Oro disponible: ${self.oro:.2f}")
        print("🎒 Mochila de inventario:")
        if not self.inventario_personal:
            print("   (La mochila está vacía)")
        else:
            for item in self.inventario_personal:
                prod = item["producto"]
                cant = item["cantidad"]
                print(f"   - {prod.nombre} x{cant}")
        print("-" * 55)

def menu_principal():
    print("=" * 55)
    print("⚔️  ¡BIENVENIDO A PYTHONQUEST: EL REINO DEL COMERCIO! ⚔️")
    print("=" * 55)

    nombre_jugador = input("Ingresa el nombre de tu héroe: ").strip()
    if not nombre_jugador:
        nombre_jugador = "Aventurero"

    heroe = Jugador(nombre=nombre_jugador, oro=300.0)
    tienda = Tienda("Tienda Mágica del Reino")

    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Ver catálogo de la tienda")
        print("2. Comprar un producto")
        print("3. Ver perfil del jugador / Mochila")
        print("4. Guardar y Salir")

        try:
            opcion = int(input("\nSelecciona una opción (1-4): "))

            if opcion == 1:
                tienda.mostrar_catalogo()

            elif opcion == 2:
                tienda.mostrar_catalogo()
                if not tienda.inventario:
                    continue

                try:
                    num_prod = int(input("\nIngresa el número del producto que deseas comprar: "))
                    if 1 <= num_prod <= len(tienda.inventario):
                        prod_seleccionado = tienda.inventario[num_prod - 1]
                        cant = int(input(f"¿Cuántas unidades de '{prod_seleccionado.nombre}' quieres comprar?: "))
                        heroe.comprar_producto(prod_seleccionado, cant)
                    else:
                        print("❌ Número de producto no válido.")
                except ValueError:
                    print("⚠️ Error: Debes ingresar un número entero válido.")

            elif opcion == 3:
                heroe.mostrar_perfil()

            elif opcion == 4:
                tienda.guardar_inventario()
                print(f"\n👋 ¡Gracias por jugar, {heroe.nombre}! ¡Hasta tu próxima aventura!")
                break

            else:
                print("❌ Opción no válida. Elige un número del 1 al 4.")

        except ValueError:
            print("⚠️ Entrada inválida: Por favor, escribe un número entre 1 y 4.")


if __name__ == "__main__":
    menu_principal()