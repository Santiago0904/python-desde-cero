# Checkpoints de los 7 niveles (respuestas juntas)

Las respuestas completas están en el `NOTAS.md` de cada nivel. Esto es el resumen para repasar antes de un parcial: si puedo responder estas 21 preguntas sin mirar, el tomo es mío.

## Nivel 1 · ¿Qué es Python?

1. **¿Qué significa "interpretado" y qué ventaja tiene?** Un programa lee mi código línea por línea y lo ejecuta al instante, sin paso de compilación. Ventaja: ciclo corto — escribo, ejecuto, veo el error, corrijo.
2. **¿Por qué domina en IA si las librerías usan C++ por dentro?** Son dos capas: C++ es el motor (rápido) y Python el volante (cómodo). Gano velocidad de escritura sin perder velocidad de ejecución.
3. **¿Qué son la indentación y las librerías?** La indentación son los espacios que marcan qué está dentro de un bloque (en vez de llaves). Las librerías son código ya escrito por otros, listo para usar: son la razón real de que Python esté en todas partes.

## Nivel 2 · print()

1. **Función vs paréntesis vs argumento.** `print` es la orden, los `()` la ejecutan y delimitan lo que le entrego, y el argumento es lo que va dentro.
2. **`sep` y `end`.** `sep` cambia lo que va ENTRE los argumentos (`sep="/"` → `2026/08/07`); `end` cambia lo que va AL FINAL (`end=""` deja el cursor en el mismo renglón).
3. **¿Por qué el comentario explica el "por qué"?** El "qué" ya lo dice el código, y además puede volverse mentira si cambio el código y no el comentario. La razón es lo único que el código no puede contar.

## Nivel 3 · Variables y tipos

1. **¿Qué hace `=`?** Guarda: toma el valor de la derecha y lo mete en la caja de la izquierda. Leerlo como "igual" haría imposible entender `puntos = puntos + 10`.
2. **Los 4 tipos y sus trampas.** `int` (sin puntos de miles), `float` (PUNTO decimal, nunca coma), `str` (`"17"` entre comillas es texto, no número), `bool` (`True`/`False` con mayúscula).
3. **¿Dinámico pero fuerte?** Dinámico: una variable puede cambiar de tipo. Fuerte: pero no mezcla tipos por su cuenta — `17 + "años"` lanza TypeError en vez de inventar un resultado.

## Nivel 4 · input(), conversión y f-strings

1. **¿Por qué `int(input())` es tan común?** Porque `input()` siempre devuelve texto y con texto no se calcula. Se ejecuta de adentro hacia afuera: primero `input()`, y su resultado entra a `int()`.
2. **¿Por qué `"5" + "3"` da `"53"`?** Entre textos el `+` concatena, no suma. Se arregla convirtiendo antes: `int("5") + int("3")` → 8.
3. **Una f-string con dos decimales.** `print(f"El promedio es {promedio:.2f}")`.

## Nivel 5 · Operadores

1. **`/`, `//` y `%`.** `/` divide y **siempre** da float (`10/2` → `5.0`); `//` se queda con la parte entera (`17//5` → 3); `%` devuelve lo que sobra (`17%5` → 2). Los tres describen la misma división: 17 = 3×5 + 2.
2. **`=` vs `==`.** Uno asigna, dos comparan. Es el error más común porque en matemáticas hay un solo símbolo para las dos ideas. Truco: **para preguntar, escribo el doble**.
3. **Traducir `edad >= 18 and (tiene_entrada or es_socio)`.** "Que sea mayor de edad, y además que tenga entrada o sea socio (con una de las dos basta)."

## Nivel 6 · Decisiones

1. **¿Por qué la indentación no es estética?** Define los bloques. En `primer_if.py`, ponerle sangría a `print("Fin del programa")` haría que un menor de edad no viera nada. Mismos caracteres, distinto programa.
2. **¿Por qué importa el orden de los elif?** Porque la cadena se detiene en la primera condición verdadera. Un 5.0 cumple `>=4.5`, `>=4.0` y `>=3.0` a la vez: gana la que esté primero. Van de la más exigente a la menos exigente.
3. **¿Cuándo `match` y cuándo no?** `match` para una variable contra muchos valores **exactos** (menús, días, comandos). `if` para **rangos** y para condiciones combinadas con and/or.

## Nivel 7 · Errores y proyecto

1. **¿Cuál error es el más peligroso?** El **lógico**: no da ningún mensaje, el programa corre completo y entrega un resultado incorrecto. Python no puede ayudar porque el código no está mal escrito, está mal pensado.
2. **¿Cómo se lee un traceback?** **De abajo hacia arriba.** Última línea = tipo de error y explicación; línea del medio (`File ... line N`) = dónde ocurrió.
3. **¿Qué regla se violó en el bug del promedio?** La **precedencia**: `/` va antes que `+`. Se arregla con paréntesis: `(nota1 + nota2) / 2`.
