monedas = int(input("¿Cuántas monedas tienes?: "))

tiene_estrella = True

tiene_suficientes_monedas = monedas >= 50
puede_vencer_boss = tiene_suficientes_monedas and tiene_estrella

print("\n=== EVALUACIÓN PARA EL BOSS 🏰 ===")
print("¿Tiene suficientes monedas (>= 50)?:", tiene_suficientes_monedas)
print("¿Puede vencer al Boss (suficientes monedas Y estrella)?:", puede_vencer_boss)