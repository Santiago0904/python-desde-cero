# =========================================================
# MISIÓN "PROGRAMA CONVERSADOR" · 1. Calculadora de promedio
# =========================================================
# Pide tres notas, las convierte a float y muestra el promedio
# con dos decimales usando f-string.

print("--- CALCULADORA DE PROMEDIO ---")
print("Escribe las notas con PUNTO decimal (ejemplo: 4.5)")

n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

promedio = (n1 + n2 + n3) / 3   # los paréntesis son obligatorios aquí

print(f"El promedio de {n1}, {n2} y {n3} es {promedio:.2f}")
