# Nivel 7 · 7.2 — Leer un traceback sin entrar en pánico
# Este programa FALLA a propósito: edad viene de input(), o sea que es texto.

edad = input("Tu edad: ")
proxima = edad + 1
print(proxima)
