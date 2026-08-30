# =========================================================
# MISIÓN "EL PROGRAMA QUE ELIGE" · 1. Clasificador de edades
# =========================================================
# niño 0-11 | adolescente 12-17 | adulto 18-64 | adulto mayor 65+
#
# El ORDEN es de menor a mayor, así que las condiciones van con <=
# y de arriba hacia abajo. Si lo hiciera al revés (empezando por 65)
# tendría que usar >=. Lo importante es que la cadena se detiene en
# la PRIMERA condición verdadera.

edad = int(input("¿Cuántos años tienes? "))

if edad < 0:
    # Caso borde que agregué yo: la edad negativa no es ninguna categoría.
    print("Esa edad no existe.")
elif edad <= 11:
    print("Categoría: NIÑO/A")
elif edad <= 17:
    print("Categoría: ADOLESCENTE")
elif edad <= 64:
    print("Categoría: ADULTO/A")
else:
    print("Categoría: ADULTO/A MAYOR")

print(f"(Edad registrada: {edad} años)")
