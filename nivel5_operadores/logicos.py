# Nivel 5 · 5.4 — Operadores lógicos

edad = 17
tiene_permiso = True

# and: las dos condiciones deben ser verdaderas
print(edad >= 18 and tiene_permiso)

# or: basta con que una sea verdadera
print(edad >= 18 or tiene_permiso)

# not: invierte el resultado
print(not tiene_permiso)

# Python permite comparaciones encadenadas (¡y se leen precioso!)
nota = 4.2
print(3.0 <= nota <= 5.0)   # ¿está entre 3.0 y 5.0?
