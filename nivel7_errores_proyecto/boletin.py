# ===== BOLETÍN INTELIGENTE =====
# Calcula el promedio de 3 notas y entrega un reporte completo
# (Versión tal cual viene en la guía, sección 7.5)

NOTA_MINIMA = 3.0          # constante: no se modifica

print("=" * 34)
print("   BOLETÍN DE CALIFICACIONES")
print("=" * 34)

nombre = input("Nombre del estudiante: ")
n1 = float(input("Nota 1: "))
n2 = float(input("Nota 2: "))
n3 = float(input("Nota 3: "))

promedio = (n1 + n2 + n3) / 3      # ¡ojo con los paréntesis!
mejor = max(n1, n2, n3)
aprobo = promedio >= NOTA_MINIMA   # guarda True o False

# Ternario: elige entre dos textos en una línea
estado = "APROBADO" if aprobo else "REPROBADO"

print(f"\nEstudiante: {nombre.title()}")
print(f"Promedio:   {promedio:.2f}")
print(f"Mejor nota: {mejor:.1f}")
print(f"Estado:     {estado}")

# Cadena de decisiones: el orden importa
if promedio >= 4.5:
    print("Desempeño: SUPERIOR 🏆")
elif promedio >= 4.0:
    print("Desempeño: ALTO")
elif promedio >= NOTA_MINIMA:
    print("Desempeño: BÁSICO")
else:
    print("Desempeño: BAJO")

# match: recomendación según lo que el estudiante quiera hacer
print("\n¿Qué quieres hacer? (repasar / mejorar / salir)")
accion = input("> ").lower()

match accion:
    case "repasar":
        print("Empieza por la materia de tu nota más baja.")
    case "mejorar":
        falta = round((4.0 * 3) - (n1 + n2 + n3), 2)
        print(f"Para llegar a 4.0 te faltan {falta} puntos en total.")
    case "salir":
        print("¡Hasta la próxima!")
    case _:
        print("No entendí esa opción.")
