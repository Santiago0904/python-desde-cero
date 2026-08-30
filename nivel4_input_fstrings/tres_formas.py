# Nivel 4 · 4.3 — Tres formas de mezclar texto y variables

nombre = "Ana"
edad = 17

# 1. Con comas: funciona, pero no controlas los espacios
print("Hola", nombre, "tienes", edad, "años")

# 2. Concatenando: obliga a convertir con str() y es incómodo
print("Hola " + nombre + ", tienes " + str(edad) + " años")

# 3. Con f-string: se lee igual que la frase final
print(f"Hola {nombre}, tienes {edad} años")
