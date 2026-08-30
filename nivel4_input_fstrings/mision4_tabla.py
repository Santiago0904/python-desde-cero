# =========================================================
# MISIÓN "PROGRAMA CONVERSADOR" · 4. Nivel jefe: tabla alineada
# =========================================================
# < alinea a la izquierda, > a la derecha, dentro de un ancho fijo.
# Como la consola usa tipografía monoespaciada (todas las letras miden
# lo mismo), las columnas quedan cuadradas.

ANCHO_NOMBRE = 12
ANCHO_NUM = 7

# Encabezado
print(f"{'ESTUDIANTE':<{ANCHO_NOMBRE}}{'N1':>{ANCHO_NUM}}{'N2':>{ANCHO_NUM}}{'N3':>{ANCHO_NUM}}{'PROM':>{ANCHO_NUM}}")
print("-" * (ANCHO_NOMBRE + ANCHO_NUM * 4))

# Estudiante 1
nombre1 = "Ana"
a1, a2, a3 = 4.5, 3.8, 4.9
prom1 = (a1 + a2 + a3) / 3
print(f"{nombre1:<{ANCHO_NOMBRE}}{a1:>{ANCHO_NUM}.1f}{a2:>{ANCHO_NUM}.1f}{a3:>{ANCHO_NUM}.1f}{prom1:>{ANCHO_NUM}.2f}")

# Estudiante 2
nombre2 = "Sebastián"
b1, b2, b3 = 3.0, 2.5, 3.4
prom2 = (b1 + b2 + b3) / 3
print(f"{nombre2:<{ANCHO_NOMBRE}}{b1:>{ANCHO_NUM}.1f}{b2:>{ANCHO_NUM}.1f}{b3:>{ANCHO_NUM}.1f}{prom2:>{ANCHO_NUM}.2f}")

# Estudiante 3
nombre3 = "María José"
c1, c2, c3 = 5.0, 4.7, 4.1
prom3 = (c1 + c2 + c3) / 3
print(f"{nombre3:<{ANCHO_NOMBRE}}{c1:>{ANCHO_NUM}.1f}{c2:>{ANCHO_NUM}.1f}{c3:>{ANCHO_NUM}.1f}{prom3:>{ANCHO_NUM}.2f}")

print("-" * (ANCHO_NOMBRE + ANCHO_NUM * 4))
promedio_curso = (prom1 + prom2 + prom3) / 3
print(f"{'PROMEDIO CURSO':<{ANCHO_NOMBRE + ANCHO_NUM * 3}}{promedio_curso:>{ANCHO_NUM}.2f}")
