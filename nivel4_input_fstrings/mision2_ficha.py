# =========================================================
# MISIÓN "PROGRAMA CONVERSADOR" · 2. Ficha de perfil
# =========================================================

ANIO_ACTUAL = 2026   # constante en MAYÚSCULAS: no se toca

nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? (números enteros) "))
ciudad = input("¿En qué ciudad vives? ")

print()
print("--- FICHA DE PERFIL ---")
# Aquí van las cuentas DENTRO de las llaves:
#   - el año en que cumple 30
#   - cuántos años le faltan
print(f"Hola {nombre.title()}, tienes {edad} años y vives en {ciudad.title()}.")
print(f"Cumplirás 30 años en el {ANIO_ACTUAL + (30 - edad)}, o sea en {30 - edad} años.")
print(f"Ya viviste aproximadamente {edad * 365:,} días.")
