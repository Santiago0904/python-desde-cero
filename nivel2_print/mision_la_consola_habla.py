# =========================================================
# MISIÓN "LA CONSOLA HABLA" · Nivel 2
# =========================================================
# OJO: los datos de la parte 1 son de ejemplo. Cámbialos por los tuyos.

# --- 1. Presentación en 4 líneas ---------------------------------
# Los dos primeros datos salen de UN SOLO print gracias al \n.
print("Me llamo Santiago Bustos\nTengo 19 años")
print("Mi comida favorita es la bandeja paisa")
print("Mi meta es terminar ingeniería de software y trabajar en backend")

print()   # un print vacío = una línea en blanco para separar

# --- 2. Dibujo con texto -----------------------------------------
# Aquí se entiende por qué los espacios importan: cada espacio corre
# el asterisco una columna a la derecha.
print("TRIÁNGULO")
print("  *")
print(" ***")
print("*****")

print()

print("CUADRADO HUECO")
print("*****")
print("*   *")
print("*   *")
print("*****")

print()

print("MI INICIAL: S")
print(" *** ")
print("*    ")
print(" *** ")
print("    *")
print(" *** ")

print()

# --- 3. sep y end -------------------------------------------------
# sep cambia lo que va ENTRE los argumentos
print("2026", "08", "07", sep="/")

# end cambia lo que va AL FINAL (por defecto es un salto de línea)
print("3...", end=" ")
print("2...", end=" ")
print("1...", end=" ")
print("¡Ya!")
