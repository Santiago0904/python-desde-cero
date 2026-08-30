# Nivel 6 · 6.5 — match-case (necesita Python 3.10 o superior)

dia = input("Escribe un día (lunes a domingo): ").lower()

match dia:
    case "lunes":
        print("Empieza la semana 💪")
    case "viernes":
        print("¡Casi libre!")
    case "sábado" | "domingo":
        print("Fin de semana 🎉")
    case _:
        print("Día normal de semana")
