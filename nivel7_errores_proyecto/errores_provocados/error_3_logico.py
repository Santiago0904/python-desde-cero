# ERROR TIPO 3 · LÓGICO — le quité los paréntesis al promedio.
# El programa NO da ningún error. Corre entero, imprime bonito... y miente.
NOTA_MINIMA = 3.0

print("=== BOLETÍN (versión con error lógico) ===")

n1 = 1.0
n2 = 1.0
n3 = 3.0

promedio = n1 + n2 + n3 / 3     # <-- sin paréntesis: divide solo n3

print(f"Notas: {n1} {n2} {n3}")
print(f"Promedio: {promedio:.2f}")
estado = "APROBADO" if promedio >= NOTA_MINIMA else "REPROBADO"
print(f"Estado: {estado}")
