# Nivel 7 · 7.3 — Depurar con prints
# BUG: siempre dice que reprobó, incluso con notas altas
nota1 = 4.0
nota2 = 5.0
promedio = nota1 + nota2 / 2      # <-- aquí está el error

print(f"DEBUG: promedio vale {promedio}")   # print espía

if promedio >= 3.0:
    print("Aprobó")
else:
    print("Reprobó")
