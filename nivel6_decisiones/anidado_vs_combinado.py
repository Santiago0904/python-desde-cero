# Nivel 6 · 6.3 — Condiciones anidadas y combinadas

edad = 16
tiene_permiso = True

# Versión anidada: un if dentro de otro
if edad >= 15:
    if tiene_permiso:
        print("Puede entrar")
    else:
        print("Necesita permiso firmado")
else:
    print("Edad insuficiente")

# Versión combinada: más corta y más clara
if edad >= 15 and tiene_permiso:
    print("Puede entrar")
