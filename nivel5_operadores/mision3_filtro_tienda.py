# =========================================================
# MISIÓN "LA CALCULADORA TOTAL" · 3. El filtro de la tienda
# =========================================================
# Lo que busco: algo entre $50.000 y $200.000, talla M,
# negro o blanco, y que haya stock.

# ---------- PRODUCTO 1: cumple todo ----------
precio = 120000
talla = "M"
color = "negro"
hay_stock = True

# UNA sola expresión lógica con las cuatro condiciones.
cumple = (
    50000 <= precio <= 200000
    and talla == "M"
    and (color == "negro" or color == "blanco")
    and hay_stock
)
print(f"Producto 1: ${precio:,}, talla {talla}, {color}, stock={hay_stock}")
print(f"  ¿Cumple? {cumple}")

# ---------- PRODUCTO 2: no cumple NADA, pero es blanco ----------
precio = 890000       # carísimo
talla = "XL"          # no es mi talla
color = "blanco"
hay_stock = True      # de este sí hay

cumple = (
    50000 <= precio <= 200000
    and talla == "M"
    and (color == "negro" or color == "blanco")
    and hay_stock
)

# La MISMA expresión pero sin los paréntesis del or:
sin_parentesis = (
    50000 <= precio <= 200000
    and talla == "M"
    and color == "negro" or color == "blanco"
    and hay_stock
)

print(f"Producto 2: ${precio:,}, talla {talla}, {color}, stock={hay_stock}")
print(f"  ¿Cumple? (con paréntesis) {cumple}")
print(f"  ¿Cumple? (SIN paréntesis) {sin_parentesis}   <-- el bug")
