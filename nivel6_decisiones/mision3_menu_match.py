# =========================================================
# MISIÓN "EL PROGRAMA QUE ELIGE" · 3. Menú con match-case
# =========================================================

NOTAS = "4.5, 3.8, 4.9"   # datos de ejemplo, quemados por ahora

print("=========== MENÚ ===========")
print("1. Consultar nota")
print("2. Ver promedio")
print("3. Ayuda")
print("4. Salir")
print("============================")

opcion = input("Elige una opción: ")

match opcion:
    case "1":
        print(f"Tus notas registradas son: {NOTAS}")
    case "2":
        n1, n2, n3 = 4.5, 3.8, 4.9
        print(f"Tu promedio es {(n1 + n2 + n3) / 3:.2f}")
    case "3":
        print("Ayuda: escribe el NÚMERO de la opción y presiona Enter.")
        print("       Si escribes cualquier otra cosa, el menú te avisa.")
    case "4" | "salir":
        # La barra | atrapa varios valores con un solo case.
        print("¡Hasta la próxima!")
    case _:
        # El comodín: cualquier otra cosa cae aquí. Siempre va de último.
        print(f"'{opcion}' no es una opción válida. Elige del 1 al 4.")
