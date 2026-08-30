# Nivel 5 · 5.5 — Precedencia: quién se ejecuta primero

print(2 + 3 * 4)          # multiplica primero: 14
print((2 + 3) * 4)        # los paréntesis mandan: 20

edad = 20
tiene_entrada = False
es_socio = True

# ¿and o or primero? Mejor no adivinar: usa paréntesis
print(edad >= 18 and (tiene_entrada or es_socio))
