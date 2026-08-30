# Nivel 3 · 3.4 — Tipado dinámico y fuerte

# DINÁMICO: la misma caja puede cambiar de tipo
dato = 17          # ahora es int
dato = "hola"      # ahora es str, y a Python le parece bien

# FUERTE: pero NO mezcla tipos a la loca
edad = 17
texto = "años"
print(edad + texto)   # ¡ERROR!
