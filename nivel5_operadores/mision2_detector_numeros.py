# =========================================================
# MISIÓN "LA CALCULADORA TOTAL" · 2. Detector de números
# =========================================================

numero = int(input("Escribe un número entero: "))

# El truco del módulo: si el residuo de dividir entre 2 es 0, es par.
print(f"¿Es par?              {numero % 2 == 0}")
print(f"¿Es múltiplo de 3?    {numero % 3 == 0}")

# Comparación encadenada: se escribe igual que en matemáticas.
# Equivale a (numero >= 1 and numero <= 100), pero se lee mucho mejor.
print(f"¿Está entre 1 y 100?  {1 <= numero <= 100}")

# Extras que salen del mismo truco:
print(f"¿Es múltiplo de 5?    {numero % 5 == 0}")
print(f"Si fuera una hora, en reloj de 24h sería la {numero % 24}")
