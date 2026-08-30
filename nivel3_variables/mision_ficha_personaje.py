# =========================================================
# MISIÓN "TU FICHA DE PERSONAJE" · Nivel 3
# =========================================================
# Datos de ejemplo: cámbialos por los tuyos.

# --- 1. Seis variables usando los cuatro tipos --------------------
nombre = "Santiago Bustos"        # str
edad = 19                         # int
estatura = 1.75                   # float
tiene_mascota = True              # bool
videojuego_favorito = "Minecraft" # str
horas_de_sueno = 6.5              # float
# OJO: la escribo "horas_de_sueno" sin tilde. La ñ y las tildes técnicamente
# funcionan en Python 3, pero la comunidad recomienda evitarlas en los nombres.

print("--- FICHA DE PERSONAJE ---")
print(nombre, edad, estatura, tiene_mascota, videojuego_favorito, horas_de_sueno)

print()
print("--- TIPO DE CADA UNA ---")
print(type(nombre))
print(type(edad))
print(type(estatura))
print(type(tiene_mascota))
print(type(videojuego_favorito))
print(type(horas_de_sueno))

print()

# --- 3. El TypeError a propósito y sus dos curas -------------------
# Esta línea, si se descomenta, revienta con TypeError:
# print("Tengo " + edad + " años")

print("Tengo", edad, "años")            # cura 1: comas (print acepta de todo)
print("Tengo " + str(edad) + " años")   # cura 2: convertir el número a texto

print()

# --- 4. Nivel jefe: el misterio de los decimales -------------------
print(0.1 + 0.2)             # NO da 0.3
print(round(0.1 + 0.2, 2))   # ahora sí se ve 0.3
print(0.1 + 0.2 == 0.3)      # ...y por eso comparar floats es peligroso
