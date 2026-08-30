# Nivel 6 · 6.2 — else y elif: la cadena de decisiones

nota = float(input("Escribe tu nota (0.0 a 5.0): "))

if nota >= 4.5:
    print("¡Excelente! 🏆")
elif nota >= 4.0:
    print("Muy bien")
elif nota >= 3.0:
    print("Aprobaste")
else:
    print("A recuperar")

print(f"Tu nota fue {nota:.1f}")
