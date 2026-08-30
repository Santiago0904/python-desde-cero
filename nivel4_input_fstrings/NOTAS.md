# Nivel 4 · input(), conversión y f-strings

> Nota de ejecución: cuando corro estos programas dándoles la entrada desde un
> archivo o por tubería, la consola no muestra lo que "tecleé", por eso en las
> salidas de abajo los mensajes de `input()` aparecen pegados uno tras otro.
> Ejecutándolos normalmente (`python archivo.py`) se ve cada pregunta y su
> respuesta en su renglón.

## Ejemplos de la guía

`suma_correcta.py` con 5 y 3 →
```
Primer número: Segundo número: 53      <-- ¡concatenó!
Primer número: Segundo número: 8       <-- ¡ahora sí sumó!
```

Esa es la trampa número uno del nivel: **`input()` SIEMPRE devuelve un string**,
aunque yo teclee un número. Con `"5" + "3"` el `+` pega los textos y da `"53"`.
Con `int(input(...))` primero convierto y ahí sí el `+` suma.

`int(input("..."))` se lee **de adentro hacia afuera**: primero se ejecuta
`input()` (devuelve texto), y ese resultado entra directo a `int()` (lo convierte).

`formatos.py` →
```
Promedio: 3.73
Promedio: 3.7
Precio: $1,250,000
Porcentaje: 87%
|Ana       |   4.5|
|Sebastián |   3.2|
```

## Misión "Programa conversador"

### 1. Calculadora de promedio (entrada 4.5 / 3.8 / 4.9)
```
El promedio de 4.5, 3.8 y 4.9 es 4.40
```
Sin el `:.2f` habría salido `4.400000000000001`. Con dos decimales queda como una
nota de verdad.

### 2. Ficha de perfil (entrada: santiago bustos / 19 / medellín)
```
--- FICHA DE PERFIL ---
Hola Santiago Bustos, tienes 19 años y vives en Medellín.
Cumplirás 30 años en el 2037, o sea en 11 años.
Ya viviste aproximadamente 6,935 días.
```
Cuentas hechas **dentro de las llaves**: `{ANIO_ACTUAL + (30 - edad)}`,
`{30 - edad}` y `{edad * 365:,}` (esta última encima con separador de miles).
También metí `.title()` dentro de la llave para que el nombre quede con
mayúsculas aunque el usuario escriba todo en minúscula.

### 3. Rómpelo — los dos ValueError

**Caso A: escribo "hola" donde va una nota.**
```
Nota 1: Traceback (most recent call last):
  File "...\mision1_promedio.py", line 10, in <module>
    n1 = float(input("Nota 1: "))
ValueError: could not convert string to float: 'hola'
```

**Caso B: escribo 4,5 con COMA en vez de punto.**
```
Nota 1: Traceback (most recent call last):
  File "...\mision1_promedio.py", line 10, in <module>
    n1 = float(input("Nota 1: "))
ValueError: could not convert string to float: '4,5'
```

**Explicación de los dos casos.** Es el mismo error por la misma razón:
`float()` recibió un texto que no representa un número. Y aquí está lo bonito del
`ValueError`: **el tipo era el correcto** (los dos son `str`, que es lo que
`float()` espera recibir), **lo que no sirve es el valor**. Por eso no es
TypeError sino ValueError.

El caso B es el más traicionero porque a mis ojos `4,5` *sí* es un número: así se
escriben los decimales en español. Pero Python usa la convención en inglés, donde
la coma es separador de miles y el punto es el decimal. Para Python `"4,5"` no es
"cuatro coma cinco", es un texto con una coma en la mitad, y no sabe qué hacer con
él.

Probé también dejar la nota **vacía** (solo Enter):
`ValueError: could not convert string to float: ''`. Mismo error, con el texto
vacío entre las comillas.

**Lo que se puede hacer hoy, sin `try/except`:** avisar clarito en el mensaje del
`input()` qué formato espero. Por eso mi calculadora imprime antes
*"Escribe las notas con PUNTO decimal (ejemplo: 4.5)"*. No evita el error, pero
evita que la persona lo cometa, que es la mitad del trabajo. La solución de verdad
(`try/except`) la aplico en el proyecto final del Nivel 7.

### 4. Nivel jefe — tabla alineada
```
ESTUDIANTE       N1     N2     N3   PROM
----------------------------------------
Ana             4.5    3.8    4.9   4.40
Sebastián       3.0    2.5    3.4   2.97
María José      5.0    4.7    4.1   4.60
----------------------------------------
PROMEDIO CURSO                      3.99
```

Cómo lo armé: los nombres alineados a la izquierda (`<`) y los números a la
derecha (`>`), cada uno en un ancho fijo. Los anchos los guardé en constantes
(`ANCHO_NOMBRE`, `ANCHO_NUM`) y los metí dentro de la llave con
`{a1:>{ANCHO_NUM}.1f}` — o sea que **dentro de una f-string se pueden anidar
llaves para que el ancho también sea una variable**. Si mañana quiero columnas
más anchas cambio un número y toda la tabla se reacomoda sola.

Los números alineados a la derecha es lo que hace que los decimales queden uno
debajo del otro. Así se leen las tablas de verdad.

---

## Checkpoint · Nivel 4

**1. ¿Por qué `int(input())` es tan común? ¿Qué hace cada función y en qué orden?**

Porque `input()` siempre devuelve texto, y con texto no se puede calcular. Cada vez
que quiero un número del usuario tengo que convertirlo. El orden es de adentro
hacia afuera: **primero** corre `input()` (muestra el mensaje, espera el Enter y
devuelve un `str`), y **ese resultado** entra como argumento de `int()`, que lo
convierte a entero. Si necesito decimales uso `float()` en vez de `int()`.

**2. Explica por qué `"5" + "3"` da `"53"` y cómo se arregla.**

Porque los dos son textos, y entre textos el `+` no suma: concatena, pega uno
detrás del otro. Es la misma operación que hace `"Hola" + "mundo"`. Se arregla
convirtiendo antes: `int("5") + int("3")` → `8`. En un programa real eso queda
como `int(input(...)) + int(input(...))`.

**3. Una f-string que muestre un promedio con dos decimales (de memoria):**

```python
print(f"El promedio es {promedio:.2f}")
```
La `f` antes de la comilla, la variable entre llaves, y dentro de las llaves
`:` seguido del formato. `.2f` = dos decimales, formato `f` de "float".
