# =========================================================
# MISIÓN "EL PROGRAMA QUE ELIGE" · 2. Ternario
# =========================================================

temperatura = float(input("¿Cuántos grados hace? "))

# --- Forma larga (if/else de 4 líneas) ---
if temperatura > 25:
    mensaje = "Hace calor"
else:
    mensaje = "Está fresco"
print(mensaje)

# --- Forma ternaria (1 línea, exactamente lo mismo) ---
mensaje = "Hace calor" if temperatura > 25 else "Está fresco"
print(mensaje)

# --- El ternario DENTRO de una f-string ---
print(f"Con {temperatura:.1f}°C: {'Hace calor' if temperatura > 25 else 'Está fresco'}")

# Ojo con el borde: 25 exactos NO es "> 25", así que da "Está fresco".
