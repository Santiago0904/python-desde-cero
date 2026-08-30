# ERROR TIPO 1 · SINTAXIS — le quité los dos puntos al if.
# Python ni siquiera arranca: no se imprime NADA, ni el encabezado.
NOTA_MINIMA = 3.0

print("=== BOLETÍN (versión con error de sintaxis) ===")

n1 = 4.5
n2 = 3.8
n3 = 4.9
promedio = (n1 + n2 + n3) / 3

if promedio >= NOTA_MINIMA     # <-- FALTAN LOS DOS PUNTOS
    print("APROBADO")
else:
    print("REPROBADO")
