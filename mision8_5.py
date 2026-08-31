try:
    cantidad = int(input("¿Cuántas pociones deseas comprar?: "))
except ValueError:
    print("❌ Error: Por favor ingresa una cantidad en números.")
else:
    total = cantidad * 15
    print(f"🛍️ Compraste {cantidad} pociones por un total de {total} monedas.")
finally:
    print("✨ Gracias por visitar la tienda de pociones.")