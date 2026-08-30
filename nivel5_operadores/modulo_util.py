# Nivel 5 · 5.2 — El operador más subestimado: el módulo (%)

numero = int(input("Escribe un número: "))
print(f"¿Es par? {numero % 2 == 0}")
print(f"¿Es múltiplo de 5? {numero % 5 == 0}")

# Un reloj de 24h: la hora 27 en realidad es la hora 3
print(f"27 horas después de medianoche son las {27 % 24}")
