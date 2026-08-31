monedas = int(input("¿Cuántas monedas tienes?: "))
pase_vip = input("¿Tienes pase VIP? (si/no): ")

if monedas >= 80 or pase_vip == "si":
    print("¡Puedes abordar el Kart Especial! 🏎️✨")
else:
    print("Necesitas 80 monedas o un pase VIP para abordar.")