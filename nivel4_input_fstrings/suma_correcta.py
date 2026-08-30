# Nivel 4 · 4.2 — Conversión de tipos (casting)

# MAL: sin convertir, se pegan como texto
a = input("Primer número: ")
b = input("Segundo número: ")
print(a + b)

# BIEN: convertimos a número entero antes de sumar
a = int(input("Primer número: "))
b = int(input("Segundo número: "))
print(a + b)
