# Nivel 6 · 6.5 — match con un menú

print("1. Sumar   2. Restar   3. Salir")
opcion = input("Elige una opción: ")

match opcion:
    case "1":
        a = float(input("a: "))
        b = float(input("b: "))
        print(f"Resultado: {a + b}")
    case "2":
        a = float(input("a: "))
        b = float(input("b: "))
        print(f"Resultado: {a - b}")
    case "3":
        print("¡Hasta luego!")
    case _:
        print("Opción no válida")
