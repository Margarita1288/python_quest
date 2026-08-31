inventario = ["Super Champiñón", "Flor de Fuego", "Caparazón Rojo"]

print("=== INSPECCIÓN INICIAL ===")
print(f"Primer ítem: {inventario[0]}")
print(f"Último ítem: {inventario[2]}") # O también inventario[-1]

inventario.append("Estrella")
inventario[1] = "Flor de Hielo"

inventario.remove("Estrella")
item_usado = inventario.pop()

print("\n=== REPORTE FINAL ===")
print(f"Ítem extraído con .pop(): {item_usado}")
print(f"Inventario final: {inventario}")