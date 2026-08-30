# Nivel 2 · print(): hacer hablar a la máquina

## Ejemplos de la guía (todos verificados)

| Archivo | Qué demuestra |
|---|---|
| `comillas.py` | Dobles y simples dan lo mismo, pero hay que abrir y cerrar con las mismas. Poner comillas simples por fuera me deja usar dobles dentro sin escapar nada. |
| `escapes.py` | `\n` salto de línea, `\t` tabulación, `\"` comilla literal. |
| `print_avanzado.py` | `sep` cambia lo que va ENTRE los argumentos; `end` cambia lo que va AL FINAL. |
| `comentarios.py` | Todo lo que va después de `#` Python lo ignora. |

Salida de `print_avanzado.py`, que es el que más se me atravesó al principio:

```
Ana Luis Sofía
Ana - Luis - Sofía
2026/08/07
Cargando...listo
```

Las tres últimas líneas salieron en un solo renglón porque `end=""` reemplazó el
salto de línea por nada. Ese es el truco de las barras de progreso.

## Misión "La consola habla"

`mision_la_consola_habla.py` →

```
Me llamo Santiago Bustos
Tengo 19 años
Mi comida favorita es la bandeja paisa
Mi meta es terminar ingeniería de software y trabajar en backend

TRIÁNGULO
  *
 ***
*****

CUADRADO HUECO
*****
*   *
*   *
*****

MI INICIAL: S
 ***
*
 ***
    *
 ***

2026/08/07
3... 2... 1... ¡Ya!
```

Dos cosas que aprendí haciéndolo:

1. **Las dos primeras líneas salen de un solo `print`** gracias al `\n`. O sea que
   la cantidad de `print` no es la cantidad de renglones.
2. **Dibujar con texto enseña que el espacio es un carácter como cualquier otro.**
   Para centrar el triángulo tuve que contar espacios a mano. Si me sobra o me
   falta uno, el dibujo se chueca. Ahí entendí por qué la guía insiste en que la
   consola es tipografía monoespaciada: todas las letras miden lo mismo.
3. Un `print()` vacío imprime una línea en blanco. Sirve para separar bloques.

## Nivel jefe · Mi diccionario de errores (mensajes copiados tal cual)

### Error 1 — Olvidar cerrar las comillas (`errores/error1_comilla_sin_cerrar.py`)

```
  File "...\error1_comilla_sin_cerrar.py", line 3
    print("Hola, mundo)
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

"unterminated string literal" = "cadena sin terminar". La flechita `^` apunta a
donde ABRIÓ la comilla, no a donde falta cerrarla. Tiene sentido: Python leyó
todo el resto de la línea buscando la comilla de cierre y llegó al final sin
encontrarla.

### Error 2 — Escribir `Print` con mayúscula (`errores/error2_print_mayuscula.py`)

```
Traceback (most recent call last):
  File "...\error2_print_mayuscula.py", line 4, in <module>
    Print("Hola, mundo")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

Este es distinto a los otros dos: aquí el programa **sí arrancó** (por eso sale
"Traceback") y se rompió al ejecutar. El error de sintaxis lo detiene antes;
el NameError lo detiene durante. Y de regalo, Python moderno me sugiere la
corrección: *"Did you mean: 'print'?"*.

### Error 3 — Mezclar tipos de comillas (`errores/error3_comillas_mezcladas.py`)

```
  File "...\error3_comillas_mezcladas.py", line 3
    print("Hola, mundo')
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

**Da exactamente el mismo error que el 1**, y eso es lo interesante: para Python
la comilla simple del final no es "cerrar", es un carácter más dentro del texto.
Abrí con doble, así que solo una doble cierra. La comilla simple ahí adentro es
tan texto como la coma.

---

## Checkpoint · Nivel 2

**1. ¿Qué diferencia hay entre la función `print`, sus paréntesis y su argumento?**

`print` es el nombre de la función: la orden. Los paréntesis son los que la
EJECUTAN y delimitan lo que le entrego (si escribo `print` sin paréntesis, Python
no la ejecuta, solo la nombra). El argumento es lo que va dentro: la información
con la que trabaja. En `print("Hola")`: `print` = orden, `()` = ejecútala,
`"Hola"` = argumento.

**2. ¿Para qué sirven `sep` y `end`? Un ejemplo de cada uno.**

- `sep` cambia el separador entre argumentos (por defecto es un espacio):
  `print("2026", "08", "07", sep="/")` → `2026/08/07`.
- `end` cambia lo que se imprime al final (por defecto es `\n`):
  `print("3...", end=" ")` deja el cursor en el mismo renglón, así la cuenta
  regresiva queda en una sola línea.

**3. ¿Por qué los comentarios deben explicar el "por qué" y no el "qué"?**

Porque el "qué" ya lo dice el código. Un comentario `# suma a y b` encima de
`a + b` no aporta nada y además puede volverse mentira si cambio el código y
olvido cambiarlo. Lo que el código NO puede decir es la razón: por qué elegí ese
valor, por qué hay que hacerlo en ese orden, qué caso raro estoy cubriendo. Eso
es lo que yo mismo no voy a recordar en tres meses.
