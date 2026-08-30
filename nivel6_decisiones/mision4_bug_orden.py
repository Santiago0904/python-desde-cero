# =========================================================
# MISIÓN "EL PROGRAMA QUE ELIGE" · 4. Nivel jefe
# El bug del ORDEN MAL PUESTO (recuadro rojo de la guía)
# =========================================================
# Este código NO da ningún error. Corre feliz y hace algo incorrecto.
# Ese es el bug silencioso: el peligroso de verdad.

nota = 5.0

print("--- VERSIÓN CON EL BUG ---")
if nota >= 3.0:
    print("Aprobaste")
elif nota >= 4.5:
    print("¡Excelente! 🏆")     # esta línea es INALCANZABLE
else:
    print("A recuperar")

print()
print("--- VERSIÓN CORREGIDA ---")
# La cura: de la condición MÁS exigente a la menos exigente.
if nota >= 4.5:
    print("¡Excelente! 🏆")
elif nota >= 3.0:
    print("Aprobaste")
else:
    print("A recuperar")
