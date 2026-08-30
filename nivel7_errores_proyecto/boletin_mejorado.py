# ============================================================
# BOLETÍN INTELIGENTE v2 — "hazlo tuyo"
# ============================================================
# Reto final del Nivel 7. Partiendo del boletin.py de la guía, con:
#   1. El bug comunicativo del "-1.2" arreglado.
#   2. Notas escritas con COMA decimal aceptadas (4,5 en vez de 4.5).
#   3. Aviso claro en vez de morir con ValueError si escriben cualquier cosa.
#   4. Validación de que la nota esté entre 0.0 y 5.0.
#   5. Barra visual del promedio.
#   6. Dos casos nuevos en el match ("meta" y "ayuda") y un case con | .
#
# NOTA sobre el estilo: la limpieza de cada nota está repetida tres veces.
# Con bucles y funciones propias esto se escribiría una sola vez, pero
# todavía no los hemos visto: en esta parte del curso solo hay variables,
# operadores, if/elif/else, ternario y match. Lo dejo repetido a propósito.

NOTA_MINIMA = 3.0     # constantes en MAYÚSCULAS: no se tocan
NOTA_MAXIMA = 5.0
META = 4.0
CANTIDAD_NOTAS = 3

print("=" * 46)
print("        BOLETÍN DE CALIFICACIONES v2")
print("=" * 46)
print(f"Escribe las notas de 0.0 a {NOTA_MAXIMA:.1f}. Puedes usar punto o coma.")
print("-" * 46)

nombre = input("Nombre del estudiante: ")
# Mejora: si no escriben nada, el boletín no puede quedar sin dueño.
nombre = nombre if nombre.strip() != "" else "Estudiante sin nombre"

# ---------- NOTA 1 ----------
texto1 = input("Nota 1: ").strip().replace(",", ".")   # 4,5 -> 4.5
valida1 = texto1.replace(".", "", 1).isdigit()         # ¿esto parece un número?
n1 = float(texto1) if valida1 else 0.0
if not valida1:
    print(f"   [!] No entendí '{texto1}'. La cuento como 0.0")

# ---------- NOTA 2 ----------
texto2 = input("Nota 2: ").strip().replace(",", ".")
valida2 = texto2.replace(".", "", 1).isdigit()
n2 = float(texto2) if valida2 else 0.0
if not valida2:
    print(f"   [!] No entendí '{texto2}'. La cuento como 0.0")

# ---------- NOTA 3 ----------
texto3 = input("Nota 3: ").strip().replace(",", ".")
valida3 = texto3.replace(".", "", 1).isdigit()
n3 = float(texto3) if valida3 else 0.0
if not valida3:
    print(f"   [!] No entendí '{texto3}'. La cuento como 0.0")

# ---------- Validación de rango ----------
hay_fuera_de_rango = n1 > NOTA_MAXIMA or n2 > NOTA_MAXIMA or n3 > NOTA_MAXIMA
if hay_fuera_de_rango:
    print(f"   [!] Alguna nota pasa de {NOTA_MAXIMA:.1f}. El boletín queda mal calculado.")

# ---------- Cálculos ----------
suma = n1 + n2 + n3
promedio = suma / CANTIDAD_NOTAS
mejor = max(n1, n2, n3)
peor = min(n1, n2, n3)
aprobo = promedio >= NOTA_MINIMA
estado = "APROBADO" if aprobo else "REPROBADO"

# ---------- Reporte ----------
print()
print("-" * 46)
# Ancho fijo para que la columna de la derecha quede cuadrada.
A = 15   # ancho de la etiqueta
print(f"{'Estudiante:':<{A}}{nombre.title()}")
print(f"{'Notas:':<{A}}{n1:.1f}  |  {n2:.1f}  |  {n3:.1f}")
print(f"{'Promedio:':<{A}}{promedio:.2f}")
print(f"{'Mejor nota:':<{A}}{mejor:.1f}")
print(f"{'Nota más baja:':<{A}}{peor:.1f}")
print(f"{'Estado:':<{A}}{estado}")

# Barra visual: 20 casillas, cada una vale 0.25 puntos.
# El min() es un caso borde que encontré probando: con una nota fuera de
# rango (7.0) la barra se salía del cajón y dibujaba 28 casillas.
llenas = min(20, int(promedio * 4))
print(f"{'Progreso:':<{A}}[{'#' * llenas}{'.' * (20 - llenas)}] {promedio / NOTA_MAXIMA:.0%}")

# Cadena de decisiones: de la más exigente a la menos exigente.
if promedio >= 4.5:
    print(f"{'Desempeño:':<{A}}SUPERIOR 🏆")
elif promedio >= META:
    print(f"{'Desempeño:':<{A}}ALTO")
elif promedio >= NOTA_MINIMA:
    print(f"{'Desempeño:':<{A}}BÁSICO")
else:
    print(f"{'Desempeño:':<{A}}BAJO")

# Mensaje personalizado según qué tan lejos está de la meta.
falta_para_meta = round((META * CANTIDAD_NOTAS) - suma, 2)
if falta_para_meta <= 0:
    print(f"{'Mensaje:':<{A}}Ya superaste la meta de {META:.1f}. Sostén el ritmo.")
elif falta_para_meta <= 1.0:
    print(f"{'Mensaje:':<{A}}Estás a nada de la meta. Un empujón y la sacas.")
else:
    print(f"{'Mensaje:':<{A}}Te falta camino, pero el semestre no se acabó.")

# ---------- Menú de acciones ----------
print()
print("¿Qué quieres hacer? (repasar / mejorar / meta / ayuda / salir)")
accion = input("> ").strip().lower()

match accion:
    case "repasar":
        print(f"Empieza por lo que te dio {peor:.1f}, que es tu nota más baja.")
    case "mejorar":
        # ===== AQUÍ ESTÁ EL BUG COMUNICATIVO ARREGLADO =====
        # Antes imprimía "te faltan -1.2 puntos", que no significa nada.
        # Ahora, si el número es negativo o cero, es porque YA llegó.
        if falta_para_meta > 0:
            print(f"Para llegar a {META:.1f} te faltan {falta_para_meta} puntos en total.")
        else:
            print(f"¡Felicitaciones! Ya pasaste la meta de {META:.1f} "
                  f"y te sobran {abs(falta_para_meta)} puntos. 🎉")
    case "meta":
        # Caso nuevo mío: ¿qué necesito en una CUARTA nota para llegar a 4.0?
        necesita = round((META * (CANTIDAD_NOTAS + 1)) - suma, 2)
        if necesita <= 0:
            print(f"Con una cuarta nota de 0.0 ya llegarías a {META:.1f}. Vas sobrado.")
        elif necesita > NOTA_MAXIMA:
            print(f"Necesitarías sacar {necesita} en la cuarta nota, "
                  f"y el máximo es {NOTA_MAXIMA:.1f}. No alcanza con una sola.")
        else:
            print(f"En una cuarta nota necesitas sacar {necesita} para llegar a {META:.1f}.")
    case "ayuda":
        print("Escribe una de estas palabras y presiona Enter:")
        print("  repasar -> te digo por dónde empezar")
        print("  mejorar -> cuántos puntos te faltan para 4.0")
        print("  meta    -> qué nota necesitas en un cuarto corte")
        print("  salir   -> cierra el boletín")
    case "salir" | "chao" | "adios":
        print("¡Hasta la próxima!")
    case _:
        print(f"No entendí '{accion}'. Escribe 'ayuda' para ver las opciones.")
