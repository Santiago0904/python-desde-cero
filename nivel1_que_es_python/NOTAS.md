# Nivel 1 · ¿Qué es Python?

## Misión "Primer Contacto"

### 1. Entorno listo
Python ya estaba instalado en el equipo. Versión usada en todo el taller:

```
$ python --version
Python 3.14.6
```

Ejecuto los archivos desde la terminal con `python archivo.py`. Como los textos
llevan tildes y algún emoji, en la consola de Windows conviene poner primero
`set PYTHONIOENCODING=utf-8` (o `$env:PYTHONIOENCODING="utf-8"` en PowerShell),
si no los acentos salen como basura.

`primer_vistazo.py` →

```
¡Aprobaste!
```

### 2. Cambiar la nota y romperlo a propósito

Con `nota = 2.5` (`reto1_nota_baja.py`) la condición `2.5 >= 3.0` es falsa, así que
entra por el `else`:

```
A recuperar
```

Después borré los 4 espacios de sangría de la línea del `print`
(`reto1_roto_indentacion.py`). Este es mi primer IndentationError, copiado tal cual:

```
  File "...\reto1_roto_indentacion.py", line 9
    print("¡Aprobaste!")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 8
```

Lo interesante: el error dice "line 9" (donde está el print) pero también menciona
"on line 8" (donde está el `if`). Python me está diciendo las dos mitades del
problema: abrí un bloque con `:` en la 8 y en la 9 no hay nada dentro.
El archivo ni siquiera llegó a ejecutarse — es un error de sintaxis, de los que
aparecen ANTES de arrancar.

### 3. El Zen de Python

`import this` en la consola:

```
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
...
```

**El principio que elijo: "Explicit is better than implicit"** (lo explícito es
mejor que lo implícito).

Lo entiendo así: el código debe decir lo que hace sin que haya que adivinarlo.
Si convierto un texto a número, se escribe `int(...)` y se ve; Python no lo hace
a mis espaldas. Por eso `"5" + 3` da error en vez de inventar un resultado:
prefiere que yo diga explícitamente qué quiero.

### 4. Nivel jefe — tres servicios famosos que usan Python

| Servicio | Para qué lo usan |
|---|---|
| **Instagram** | Su backend está construido con Django (framework web de Python). Es uno de los despliegues de Django más grandes que existen. |
| **Dropbox** | El cliente de escritorio (el programa que sincroniza la carpeta) está hecho en gran parte en Python. |
| **Blender** | El programa de 3D gratuito: toda su parte de scripting y complementos se programa en Python. |

**El que me sorprendió:** Dropbox — y sobre todo el dato de que **Guido van Rossum,
el creador de Python, trabajó ahí varios años**. No me imaginaba que un programa
de escritorio "de verdad", instalado en millones de computadores, tuviera Python
adentro; yo pensaba que Python era solo para páginas web y datos.

---

## Checkpoint · Nivel 1

**1. ¿Qué significa que Python sea "interpretado" y qué ventaja tiene para quien
está aprendiendo?**

Que hay un programa (el intérprete) que lee mi código línea por línea y lo va
ejecutando al momento. No hay un paso previo de compilar y esperar. La ventaja
para el que aprende es el ciclo corto: escribo dos líneas, ejecuto, veo el
resultado o el error, corrijo. Me equivoco rápido y barato, que es justo como se
aprende.

**2. ¿Por qué Python domina en inteligencia artificial si por dentro las librerías
usan C++?**

Porque son dos capas distintas. C++ es rapidísimo pero incómodo de escribir;
Python es cómodo de escribir pero más lento. Entonces las librerías de IA hacen
las cuentas pesadas en C++ y me dejan a mí manejarlas desde Python. Como dice la
guía: Python es el volante y C++ es el motor. Yo gano velocidad de escribir sin
perder velocidad de ejecución.

**3. ¿Qué son la indentación y las librerías, y por qué son tan importantes?**

- **Indentación:** los espacios al principio de la línea. En otros lenguajes se
  usan llaves `{ }` para marcar qué está dentro de un `if`; en Python lo marca la
  sangría. Por eso no es decoración: mover un espacio cambia qué se ejecuta.
  Ya lo comprobé con el IndentationError de arriba.
- **Librerías:** paquetes de código que ya escribió otra gente y que puedo usar en
  mi programa. Son la razón real de que Python esté en todas partes: si necesito
  gráficos, datos o IA, alguien ya construyó la herramienta y la publicó gratis
  en PyPI. No arranco de cero.
