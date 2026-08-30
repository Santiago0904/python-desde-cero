# Mi diccionario de errores de Python

Todos estos errores los provoqué yo a propósito durante el taller y copié el mensaje **tal cual lo devolvió Python 3.14.6**. La guía lo pide en el Nivel 2 ("tener ese diccionario de errores propio te ahorrará horas") y lo fui completando hasta el Nivel 7.

## Cómo se dividen

| Momento | Qué pasa | Errores de esta familia |
|---|---|---|
| **Antes de ejecutar** | Python no entiende el archivo y no arranca. No se imprime NADA. | `SyntaxError`, `IndentationError` |
| **Durante la ejecución** | El programa arranca, imprime algo y se muere a mitad de camino con un traceback. | `NameError`, `TypeError`, `ValueError`, `ZeroDivisionError` |
| **Nunca** | No hay mensaje. El programa corre feliz y da un resultado incorrecto. | Errores **lógicos** |

La señal para distinguir los dos primeros de un vistazo: **si ves salida antes del error, el programa sí arrancó.**

---

## 1. IndentationError · borrar la sangría

Archivo: `nivel1_que_es_python/reto1_roto_indentacion.py`

```
  File "...\reto1_roto_indentacion.py", line 9
    print("¡Aprobaste!")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 8
```

**Qué revisar:** que el bloque de adentro tenga 4 espacios, y que todo el bloque tenga los mismos. Nunca mezclar tabs y espacios. Fíjate que el mensaje da las dos líneas: dónde falta la sangría (9) y qué la exigía (el `if` de la 8).

## 2. SyntaxError · comilla sin cerrar

Archivo: `nivel2_print/errores/error1_comilla_sin_cerrar.py`

```
  File "...\error1_comilla_sin_cerrar.py", line 3
    print("Hola, mundo)
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

**Qué revisar:** la flecha apunta a donde ABRIÓ la comilla, no a donde falta cerrarla.

## 3. SyntaxError · mezclar tipos de comillas

Archivo: `nivel2_print/errores/error3_comillas_mezcladas.py`

```
    print("Hola, mundo')
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

**Es el mismo error que el 2**, y eso es lo importante: para Python la comilla simple del final es un carácter más dentro del texto, no un cierre. Se abre y se cierra con la misma.

## 4. SyntaxError · faltan los dos puntos del if

Archivo: `nivel7_errores_proyecto/errores_provocados/error_1_sintaxis.py`

```
    if promedio >= NOTA_MINIMA     # <-- FALTAN LOS DOS PUNTOS
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: expected ':'
```

**Qué revisar:** todo lo que abre bloque (`if`, `elif`, `else`, `match`, `case`) termina en `:`. Python moderno dice exactamente qué esperaba.

## 5. NameError · Print con mayúscula

Archivo: `nivel2_print/errores/error2_print_mayuscula.py`

```
Traceback (most recent call last):
  File "...\error2_print_mayuscula.py", line 4, in <module>
    Print("Hola, mundo")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

**Qué revisar:** mayúsculas/minúsculas, o una variable escrita distinto de como se creó, o usada antes de existir. Python moderno sugiere la corrección.

## 6. TypeError · texto + número

Archivos: `nivel3_variables/tipado.py` y `nivel7_errores_proyecto/error_ejemplo.py`

```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

```
TypeError: can only concatenate str (not "int") to str
```

Son el mismo problema visto desde los dos lados: `17 + "años"` (número primero) y `"17" + 1` (texto primero). El segundo aparece siempre que uso `input()` sin convertir.

**Cura:** `str(numero)` para pegar, o `int()` / `float()` para calcular. O usar f-strings, que no necesitan conversión.

## 7. ValueError · el usuario escribió cualquier cosa

Archivo: `nivel4_input_fstrings/mision1_promedio.py`

```
ValueError: could not convert string to float: 'hola'
ValueError: could not convert string to float: '4,5'
ValueError: could not convert string to float: ''
```

Tres versiones del mismo error: texto que no es número, decimal con **coma** en vez de punto, y campo vacío (Enter pelado).

**La diferencia con TypeError:** aquí el **tipo** era el correcto (`float()` espera un str y recibió un str); lo que no sirve es el **valor**.

**Cura sin `try/except`** (lo que hice en `boletin_mejorado.py`): limpiar con `.replace(",", ".")` y validar con `.isdigit()` antes de convertir.

## 8. ZeroDivisionError · dividir entre cero

Archivo: `nivel5_operadores/mision1_calculadora_total.py`, con segundo número `0`

```
Traceback (most recent call last):
  File "...\mision1_calculadora_total.py", line 19, in <module>
    print(f"{'División (a / b):':<{ANCHO_ETIQUETA}}{a / b:>{ANCHO_RESULTADO}}")
                                                    ~~^~~
ZeroDivisionError: division by zero
```

Alcanza a imprimir suma, resta y multiplicación y revienta en la división. Afecta a los tres operadores: `/`, `//` y `%`.

**Cura:** un `if` antes de dividir.

## 9. Errores LÓGICOS (los que no salen aquí porque no dan mensaje)

| Bug | Dónde | Síntoma | Causa |
|---|---|---|---|
| Promedio mal calculado | `nivel7/bug_logico.py` | Dice 6.5 donde debería decir 4.5 | `n1 + n2 / 2` sin paréntesis: precedencia |
| Promedio que aprueba a quien reprobó | `nivel7/errores_provocados/error_3_logico.py` | Dice 3.00 (APROBADO) donde debería decir 1.67 | Igual: faltan paréntesis |
| elif inalcanzable | `nivel6/mision4_bug_orden.py` | Un 5.0 sale como "Aprobaste" y nunca como "Excelente" | La condición general va primero y se traga los casos particulares |
| Filtro de tienda que deja pasar todo | `nivel5/mision3_filtro_tienda.py` | Un producto de $890.000 talla XL pasa el filtro | Falta paréntesis en el `or`: `and` se evalúa primero |
| Barra de progreso desbordada | `nivel7/boletin_mejorado.py` | 28 casillas en una barra de 20 | No validaba el tope |

**Cómo se cazan:** print espía (`print(f"DEBUG: x = {x}")`) y prueba de escritorio con datos cuyo resultado ya conozco.

---

## Protocolo antipánico (de la guía, Nivel 7)

1. Leer el error completo, **de abajo hacia arriba**. La respuesta suele estar escrita ahí.
2. Ir a la línea que indica, **y mirar también la anterior**.
3. Imprimir las variables sospechosas con `print(f"DEBUG: x = {x}")` y comparar con lo que ESPERABA.
4. Si no hay error pero el resultado es raro: **prueba de escritorio** con datos cuyo resultado conozco.
5. Explicárselo a alguien (o a un pato de goma). Verbalizarlo línea por línea hace aparecer el error solo.
