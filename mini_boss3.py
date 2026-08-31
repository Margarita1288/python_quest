nombre = input("Ingresa tu nombre de jugador: ")
monedas_totales = int(input("¿Cuántas monedas tienes en tu inventario?: "))
precio_item = int(input("¿Cuál es el precio del objeto que deseas comprar?: "))
cantidad = int(input("¿Cuántos objetos deseas comprar?: "))

costo_total = precio_item * cantidad
monedas_restantes = monedas_totales - costo_total

compra_exitosa = monedas_totales >= costo_total

print("          TIENDA DE TOAD 🍄🛒             ")
print(f"Cliente: {nombre}")
print(f"Costo total de la compra: {costo_total} monedas")
print(f"Monedas restantes: {monedas_restantes} monedas")
print(f"¿Compra exitosa?: {compra_exitosa}")