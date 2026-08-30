# ERROR TIPO 2 · TIEMPO DE EJECUCIÓN — quité la limpieza del input.
# El programa arranca bien y se rompe a mitad de camino cuando el
# usuario escribe la nota con coma (4,5), que es como se escribe en Colombia.
NOTA_MINIMA = 3.0

print("=== BOLETÍN (versión con error de ejecución) ===")

n1 = float(input("Nota 1: "))   # <-- sin .replace(",", ".") ni validación
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

promedio = (n1 + n2 + n3) / 3
print(f"Promedio: {promedio:.2f}")
