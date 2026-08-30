# Nivel 6 · 6.4 — El operador ternario

nota = 4.2

# Forma larga: 4 líneas
if nota >= 3.0:
    estado = "APROBADO"
else:
    estado = "REPROBADO"

# Forma ternaria: 1 línea, exactamente lo mismo
estado = "APROBADO" if nota >= 3.0 else "REPROBADO"

print(estado)

# También sirve directamente dentro de una f-string
edad = 17
print(f"Eres {'mayor' if edad >= 18 else 'menor'} de edad")
