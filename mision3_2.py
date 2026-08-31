monedas_fase1 = int(input("Ingresa las monedas de la Fase 1: "))
monedas_fase2 = int(input("Ingresa las monedas de la Fase 2: "))

total_monedas = monedas_fase1 + monedas_fase2
total_estrella = total_monedas * 2

print("\n=== RESUMEN DE MONEDAS 🪙 ===")
print("Total de monedas recolectadas:", total_monedas)
print("¡Total con Estrella Multiplicadora ⭐ (x2):", total_estrella)