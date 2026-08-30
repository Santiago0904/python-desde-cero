# =========================================================
# MISIÓN "LA CALCULADORA TOTAL" · 1. Las 7 operaciones
# =========================================================
# Pide dos números ENTEROS (como el ejemplo 5.2 de la guía: 17 y 5)
# y muestra las siete operaciones con las etiquetas alineadas a la
# izquierda y los resultados a la derecha.

ANCHO_ETIQUETA = 24
ANCHO_RESULTADO = 10

a = int(input("Primer número: "))
b = int(input("Segundo número: "))

print()
print(f"--- OPERACIONES CON {a} Y {b} ---")
print(f"{'Suma (a + b):':<{ANCHO_ETIQUETA}}{a + b:>{ANCHO_RESULTADO}}")
print(f"{'Resta (a - b):':<{ANCHO_ETIQUETA}}{a - b:>{ANCHO_RESULTADO}}")
print(f"{'Multiplicación (a*b):':<{ANCHO_ETIQUETA}}{a * b:>{ANCHO_RESULTADO}}")
print(f"{'División (a / b):':<{ANCHO_ETIQUETA}}{a / b:>{ANCHO_RESULTADO}}")
print(f"{'División entera (//):':<{ANCHO_ETIQUETA}}{a // b:>{ANCHO_RESULTADO}}")
print(f"{'Residuo (a % b):':<{ANCHO_ETIQUETA}}{a % b:>{ANCHO_RESULTADO}}")
print(f"{'Potencia (a ** 2):':<{ANCHO_ETIQUETA}}{a ** 2:>{ANCHO_RESULTADO}}")

# CASO BORDE CONOCIDO: si el segundo número es 0, las tres divisiones
# (/, // y %) revientan con ZeroDivisionError. Todavía no tengo if para
# protegerlo — eso llega en el Nivel 6 y lo aplico en el proyecto final.
