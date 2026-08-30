# Python Desde Cero · Niveles 1–7 (Parte 1)

Taller resuelto de la guía **"Python Desde Cero · Serie Niveles 1—7, Edición 2026"**.
Están los ejemplos de cada sección, las cuatro misiones ("Reto de Observador") de cada nivel, los checkpoints respondidos y el proyecto final.

- **Autor:** Santiago Bustos
- **Python usado:** 3.14.6 (el `match` necesita 3.10 o superior)
- **Sin librerías externas.** Todo con la librería estándar.

## Cómo ejecutar

```bash
python nivel1_que_es_python/primer_vistazo.py
```

En Windows, si los acentos o los emojis salen como basura en la consola:

```powershell
$env:PYTHONIOENCODING = "utf-8"      # PowerShell
set PYTHONIOENCODING=utf-8           # cmd
```

Los programas que piden datos se pueden alimentar desde la terminal:

```bash
printf '4.5\n3.8\n4.9\nmejorar\n' | python nivel7_errores_proyecto/boletin_mejorado.py
```

## Mapa del repositorio

| Carpeta | Nivel | Contenido |
|---|---|---|
| `nivel1_que_es_python/` | 1 · Los cimientos | Primer vistazo, el IndentationError provocado, el Zen de Python |
| `nivel2_print/` | 2 · Primer programa | Comillas, escapes, `sep`/`end`, comentarios, dibujos ASCII, los 3 errores del primer día |
| `nivel3_variables/` | 3 · La memoria | Variables, los 4 tipos, `type()`, tipado dinámico y fuerte, `0.1 + 0.2` |
| `nivel4_input_fstrings/` | 4 · Conversación | `input()`, casting, f-strings, formatos `:.2f` `:,` `:.0%`, tabla alineada |
| `nivel5_operadores/` | 5 · Las herramientas | Las 5 familias, `//` y `%`, lógicos, precedencia, filtro de tienda |
| `nivel6_decisiones/` | 6 · El poder de decidir | `if`/`elif`/`else`, anidados, ternario, `match`-`case`, el bug del orden |
| `nivel7_errores_proyecto/` | 7 · El jefe final | Tracebacks, depurar con prints, **proyecto final: el boletín inteligente** |
| `docs/` | — | Diccionario de errores y checkpoints |

Cada carpeta de nivel tiene su **`NOTAS.md`** con las salidas reales de cada programa, las respuestas del checkpoint y lo que fui aprendiendo.

## El proyecto final

`nivel7_errores_proyecto/` tiene dos versiones del boletín:

- **`boletin.py`** — tal cual viene en la guía. Incluye el bug comunicativo que el propio libro señala: al pedir "mejorar" con notas altas responde *"te faltan **-1.2** puntos"*.
- **`boletin_mejorado.py`** — el reto "hazlo tuyo". Arregla ese bug y agrega: acepta la coma decimal (`4,5`), avisa en vez de morir con `ValueError`, valida el rango 0.0–5.0, barra de progreso, mensajes por rango y dos `case` nuevos (`meta` y `ayuda`).

```
==============================================
        BOLETÍN DE CALIFICACIONES v2
==============================================
Estudiante:    Sofía Ramírez
Notas:         4.5  |  3.8  |  4.9
Promedio:      4.40
Mejor nota:    4.9
Nota más baja: 3.8
Estado:        APROBADO
Progreso:      [#################...] 88%
Desempeño:     ALTO
Mensaje:       Ya superaste la meta de 4.0. Sostén el ritmo.

¿Qué quieres hacer? (repasar / mejorar / meta / ayuda / salir)
> mejorar
¡Felicitaciones! Ya pasaste la meta de 4.0 y te sobran 1.2 puntos. 🎉
```

## Archivos que fallan a propósito

Cuatro archivos **no compilan**, y así debe ser: son los errores de sintaxis que la guía manda a provocar para aprender a leerlos.

- `nivel1_que_es_python/reto1_roto_indentacion.py` → `IndentationError`
- `nivel2_print/errores/error1_comilla_sin_cerrar.py` → `SyntaxError`
- `nivel2_print/errores/error3_comillas_mezcladas.py` → `SyntaxError`
- `nivel7_errores_proyecto/errores_provocados/error_1_sintaxis.py` → `SyntaxError`

Otros fallan al ejecutarse (`NameError`, `TypeError`, `ValueError`) o dan un resultado incorrecto sin quejarse (los lógicos). Todos están catalogados con su mensaje real en [`docs/DICCIONARIO-DE-ERRORES.md`](docs/DICCIONARIO-DE-ERRORES.md).

## Lo que cubre este tomo (y lo que no)

**Sí:** variables, los 4 tipos, `print()`, `input()`, casting, f-strings y formatos, los 5 grupos de operadores, `if`/`elif`/`else`, ternario, `match`-`case`, lectura de tracebacks y depuración con prints.

**Todavía no:** bucles, funciones propias, listas, tuplas, diccionarios y `try`/`except`. Por eso hay código repetido a propósito (por ejemplo, la limpieza de cada nota en el boletín está escrita tres veces): con un bucle sería una sola, pero eso llega en la parte 2.
