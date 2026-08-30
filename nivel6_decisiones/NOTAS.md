# Nivel 6 · Decisiones: if, elif, ternario y match

## Ejemplos de la guía

`primer_if.py`, la prueba que demuestra el poder de la indentación:

| Entrada | Salida |
|---|---|
| `20` | `Eres mayor de edad` / `Puedes votar` / `Fin del programa` |
| `15` | `Fin del programa` |

Con 15, las dos líneas de adentro del `if` no se ejecutaron, pero
"Fin del programa" sí. La diferencia son **4 espacios**: las dos primeras están
corridas (dentro del if) y la última no (fuera). Nada más. Si le pongo sangría a
la última, un menor de edad ya no vería ningún mensaje.

`calificador.py` con 4.2 → `Muy bien` + `Tu nota fue 4.2`.
Python revisó `4.2 >= 4.5` (falso), luego `4.2 >= 4.0` (verdadero), imprimió y
**se saltó todo lo demás**, aunque 4.2 también sea mayor que 3.0.

`match_basico.py` con "sábado" → `Fin de semana 🎉` (lo atrapó el
`case "sábado" | "domingo"`). El `.lower()` del input hace que "SÁBADO" o "Sábado"
también funcionen.

## Misión "El programa que elige"

### 1. Clasificador de edades — probado en TODOS los bordes

| Entrada | Salida | ¿Correcto? |
|---|---|---|
| `-3` | Esa edad no existe. | ✔ (caso borde que agregué yo) |
| `0` | NIÑO/A | ✔ |
| **`11`** | NIÑO/A | ✔ borde |
| **`12`** | ADOLESCENTE | ✔ borde |
| **`17`** | ADOLESCENTE | ✔ borde |
| **`18`** | ADULTO/A | ✔ borde |
| `64` | ADULTO/A | ✔ |
| `65` | ADULTO/A MAYOR | ✔ borde |
| `90` | ADULTO/A MAYOR | ✔ |

Escribí la cadena de menor a mayor (`<= 11`, `<= 17`, `<= 64`, else) porque los
rangos vienen dados por su tope. Y los bordes son justo donde se rompen estos
programas: 11 y 12 son categorías distintas separadas por un solo año.

Agregué de mi cosecha el `if edad < 0` al principio, porque si no, una edad
negativa caía en "NIÑO/A" (−3 sí es `<= 11`). Nadie me lo pidió, pero probando los
bordes se veía feo.

### 2. Ternario con la temperatura

| Entrada | Salida |
|---|---|
| `30` | Hace calor |
| `25` | Está fresco |
| `18` | Está fresco |

Las tres líneas del programa (if largo, ternario y ternario dentro de la f-string)
imprimen siempre lo mismo, que era el punto del ejercicio: **es exactamente la
misma decisión escrita de tres formas.**

```python
mensaje = "Hace calor" if temperatura > 25 else "Está fresco"
print(f"Con {temperatura:.1f}°C: {'Hace calor' if temperatura > 25 else 'Está fresco'}")
```

Ojo con el borde de 25: la condición es `> 25`, no `>= 25`, así que 25 exactos da
"Está fresco". No es un bug, es una decisión — pero hay que saber que la tomé.

Detalle de sintaxis: dentro de la f-string los textos del ternario van con
**comillas simples**, porque las dobles ya están usadas por la f-string.

### 3. Menú con match-case — las 5 rutas probadas

| Opción | Salida |
|---|---|
| `1` | Tus notas registradas son: 4.5, 3.8, 4.9 |
| `2` | Tu promedio es 4.40 |
| `3` | Ayuda: escribe el NÚMERO de la opción... |
| `4` | ¡Hasta la próxima! |
| `9` | '9' no es una opción válida. Elige del 1 al 4. |

Dos cosas que aproveché de `match`:
- `case "4" | "salir"` — la barra atrapa los dos valores con un solo caso, así que
  también funciona si el usuario escribe la palabra.
- `case _` de último, para que **ningún valor quede sin respuesta**. Un menú sin
  comodín se queda mudo cuando alguien se equivoca, y eso parece que se colgó.

También noté que las opciones se comparan como **texto** (`case "1"`, con
comillas), porque `input()` devuelve texto y aquí no lo convertí. Si lo hubiera
convertido con `int()`, un usuario escribiendo "hola" me rompería el programa con
ValueError antes de llegar al menú. Dejarlo como texto es más seguro.

### 4. Nivel jefe — el bug del orden mal puesto

Código del recuadro rojo, escrito tal cual, con `nota = 5.0`:

```python
if nota >= 3.0:
    print("Aprobaste")
elif nota >= 4.5:
    print("¡Excelente! 🏆")
else:
    print("A recuperar")
```

**Prueba de escritorio con nota = 5.0** (ejecutando a mano, línea por línea):

| Paso | Qué evalúa Python | Resultado | Qué hace |
|---|---|---|---|
| 1 | `5.0 >= 3.0` | **True** | Entra al bloque, imprime "Aprobaste" |
| 2 | — | — | **Se salta el elif y el else sin mirarlos** |
| 3 | fin | — | Termina |

Salida real:
```
--- VERSIÓN CON EL BUG ---
Aprobaste

--- VERSIÓN CORREGIDA ---
¡Excelente! 🏆
```

Un 5.0 (la nota máxima) sale clasificado como "Aprobaste" pelado. El `elif nota
>= 4.5` es **código inalcanzable**: no existe ninguna nota que llegue ahí, porque
toda nota mayor o igual a 4.5 también es mayor o igual a 3.0 y ya se fue por la
primera puerta. Y Python no se queja, porque sintácticamente está perfecto.

**La regla del elif que había violado, en una frase:** en una cadena if/elif, las
condiciones se evalúan en orden y se detiene en la primera verdadera, así que hay
que ponerlas **de la más exigente a la menos exigente** — si la general va
primero, se traga todos los casos particulares.

---

## Checkpoint · Nivel 6

**1. ¿Por qué la indentación en Python no es estética? Ejemplo de cómo cambia el
significado.**

Porque es lo que define qué está DENTRO de un bloque; hace el trabajo que en otros
lenguajes hacen las llaves. Ejemplo real de `primer_if.py`:

```python
if edad >= 18:
    print("Puedes votar")
print("Fin del programa")     # SIN sangría: se ejecuta siempre
```

Si le pongo cuatro espacios a la última línea, se mete dentro del `if` y un menor
de edad ya no ve absolutamente nada. Mismo texto, mismo orden, mismos caracteres;
solo cambié espacios en blanco y cambié el programa.

**2. ¿Por qué el orden de los elif es tan importante?**

Porque la cadena se evalúa de arriba abajo y se **detiene en la primera condición
verdadera**. En la cadena de notas, un 5.0 cumple `>= 4.5`, `>= 4.0` y `>= 3.0`
al mismo tiempo: las tres son verdad. Lo único que decide cuál gana es cuál está
primero. Por eso van de la más exigente a la menos exigente; al revés, la primera
se traga todo y las de abajo se vuelven inalcanzables (lo demostré arriba con el
5.0 saliendo como "Aprobaste").

**3. ¿Cuándo conviene `match` en vez de una cadena de elif, y cuándo no?**

**Sí conviene** cuando comparo UNA variable contra muchos valores **exactos**:
menús, comandos, días de la semana, códigos. Ahí seis `elif` seguidos repitiendo
`opcion ==` son puro ruido, y `match` además me deja agrupar con `|` y cerrar con
el comodín `_`.

**No conviene** cuando comparo **rangos** (`>= 4.5`, `entre 1 y 100`) o cuando la
condición combina varias variables con `and`/`or`. Eso es territorio del `if`,
porque `match` compara valores, no condiciones. Mi clasificador de edades no se
puede hacer con `match`: son rangos.
