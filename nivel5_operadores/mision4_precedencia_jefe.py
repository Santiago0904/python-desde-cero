# =========================================================
# MISIÓN "LA CALCULADORA TOTAL" · 4. Nivel jefe
# =========================================================
# MIS PREDICCIONES ANTES DE EJECUTAR (escritas primero, sin hacer trampa):
#   10 / 2     -> 5.0   (la división normal SIEMPRE devuelve float)
#   10 // 3    -> 3     (división entera: se queda con la parte entera)
#   2 ** 3 ** 2 -> 64   <-- me equivoqué, ver NOTAS.md

print(10 / 2)
print(10 // 3)
print(2 ** 3 ** 2)

# La comprobación de por qué:
print("¿Se lee (2**3)**2?", (2 ** 3) ** 2)   # 8**2  = 64
print("¿O se lee 2**(3**2)?", 2 ** (3 ** 2)) # 2**9  = 512
