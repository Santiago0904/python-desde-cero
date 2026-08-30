# Nivel 4 · 4.4 — Formatos: que los números se vean decentes

promedio = 3.7333333333333334
precio = 1250000

print(f"Promedio: {promedio:.2f}")     # 2 decimales
print(f"Promedio: {promedio:.1f}")     # 1 decimal
print(f"Precio: ${precio:,}")          # separador de miles
print(f"Porcentaje: {0.87:.0%}")       # como porcentaje

# Alineación: útil para hacer tablas en consola
print(f"|{'Ana':<10}|{4.5:>6}|")
print(f"|{'Sebastián':<10}|{3.2:>6}|")
