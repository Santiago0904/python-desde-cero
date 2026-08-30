# Nivel 7 · Errores, depuración y proyecto final

## Los ejemplos de la guía

### `error_ejemplo.py` — leer un traceback

```
Tu edad: 17
Traceback (most recent call last):
  File "...\error_ejemplo.py", line 5, in <module>
    proxima = edad + 1
              ~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

Leído **de abajo hacia arriba**, como dice la guía:

1. Última línea: `TypeError` — mezclé tipos. "solo se puede concatenar str con str, no int".
2. Línea del medio: `line 5` — ahí ocurrió, y me muestra la línea culpable con `~~~~~^~~` señalando el `+`.
3. Diagnóstico: `edad` es texto porque viene de `input()`, y le estoy sumando 1. La cura la sé desde el Nivel 4: `edad = int(input("Tu edad: "))`.

### `bug_logico.py` — cazar un bug con un print espía

```
DEBUG: promedio vale 6.5
Aprobó
```

El promedio de 4.0 y 5.0 debería ser 4.5, no 6.5. **Ningún error, ningún mensaje rojo**: solo un número equivocado. El print espía lo delató.

Causa: precedencia (Nivel 5). `nota1 + nota2 / 2` divide primero y suma después, o sea `4.0 + (5.0/2)` = `4.0 + 2.5` = 6.5. Cura: `(nota1 + nota2) / 2`. Comprobado en `bug_logico_arreglado.py` → `DEBUG: promedio vale 4.5`.

## PROYECTO FINAL

### `boletin.py` — la versión de la guía, tal cual

Ejecutado con los datos exactos del libro:

```
==================================
   BOLETÍN DE CALIFICACIONES
==================================
Estudiante: Sofía Ramírez
Promedio:   4.40
Mejor nota: 4.9
Estado:     APROBADO
Desempeño: ALTO

¿Qué quieres hacer? (repasar / mejorar / salir)
> mejorar
Para llegar a 4.0 te faltan -1.2 puntos en total.
```

Reproduce el bug comunicativo del libro: **-1.2 puntos**. Técnicamente correcto (ya se pasó de 4.0), comunicativamente feo.

### `boletin_mejorado.py` — reto final "hazlo tuyo"

#### 1. Los tres juegos de datos

| Caso | Notas | Promedio | Estado | Desempeño |
|---|---|---|---|---|
| Altas | 4.5 / 3.8 / 4.9 | 4.40 | APROBADO | ALTO |
| Bajas | 2.0 / 1.5 / 2.8 | 2.10 | REPROBADO | BAJO |
| **Borde exacto 3.0** | 3.0 / 3.0 / 3.0 | 3.00 | **APROBADO** | **BÁSICO** |

El borde de 3.0 es el que importaba: la condición es `promedio >= NOTA_MINIMA`, o sea que 3.0 clavado **sí aprueba**. Si estuviera escrita con `>` en vez de `>=`, este estudiante reprobaría por nada y nadie se daría cuenta hasta que reclamara.

#### 2. El bug comunicativo, arreglado

Antes: `Para llegar a 4.0 te faltan -1.2 puntos en total.`

Ahora:

```
¡Felicitaciones! Ya pasaste la meta de 4.0 y te sobran 1.2 puntos. 🎉
```

Lo resolví con un `if falta_para_meta > 0:` y, del lado del else, `abs()` para mostrar el número en positivo. Un número negativo en un mensaje al usuario casi siempre significa que faltó un `if`.

#### 3. Mis mejoras (más de las dos que pedía el reto)

| # | Mejora | Por qué la hice |
|---|---|---|
| 1 | **Acepta coma decimal**: `.replace(",", ".")` | En Colombia escribimos 4,5. Era el ValueError más probable de todos, y el usuario no tiene la culpa de que Python hable inglés. |
| 2 | **No muere si escriben cualquier cosa**: valido con `.isdigit()` antes de convertir y aviso `[!] No entendí 'hola'. La cuento como 0.0` | Antes el programa se caía entero y perdía las notas ya escritas. Ahora avisa y sigue. |
| 3 | **Valida el rango 0.0–5.0** | Una nota de 7.0 daba "SUPERIOR" tan tranquila. |
| 4 | **Barra de progreso** `[#################...] 88%` | Se ve de un vistazo. |
| 5 | **Mensaje personalizado por rango** (ya llegó / le falta poco / le falta camino) | El reto lo sugería y le da tono humano al boletín. |
| 6 | **Dos `case` nuevos**: `meta` (qué nota necesita en un cuarto corte) y `ayuda`; más un case con barra para `salir`, `chao` y `adios` | El `meta` es el que más me gustó: usa una ecuación despejada y tiene sus propios casos borde. |
| 7 | **Nombre vacío** → "Estudiante sin nombre" | Probando, un Enter en blanco dejaba el boletín sin dueño. |

**Casos borde nuevos que encontré probando mis propias mejoras:**

- Con notas 7/7/7 la barra se salía del cajón: dibujaba 28 casillas. Lo arreglé con `min(20, int(promedio * 4))`.
- En `case "meta"` con notas muy bajas la cuenta pedía **9.7**, que es imposible. Ahora responde: *"Necesitarías sacar 9.7 y el máximo es 5.0. No alcanza con una sola."* Ese `if` extra es exactamente el mismo tipo de arreglo que el del -1.2.

**Deuda que dejo anotada:** la limpieza de la nota está copiada tres veces, una por nota. Con un bucle y una función sería una sola vez, pero eso todavía no lo hemos visto. Lo dejé comentado en el archivo.

## Jefe final · Los 3 tipos de error, provocados a propósito

Carpeta `errores_provocados/`. Uno por archivo, con el mensaje real copiado.

### Error 1 · SINTAXIS — le quité los dos puntos al `if`

```
  File "...\error_1_sintaxis.py", line 12
    if promedio >= NOTA_MINIMA     # <-- FALTAN LOS DOS PUNTOS
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: expected ':'
```

- **Cómo lo detecté:** solo. Es imposible no verlo, porque **no se imprimió absolutamente nada**, ni siquiera el encabezado que va antes del error.
- **Por qué:** los errores de sintaxis pasan **antes** de ejecutar. Python lee todo el archivo primero; si no lo entiende, no arranca nada.
- **Cómo lo arreglé:** poner los dos puntos. Python moderno hasta me dijo qué esperaba: `expected ':'`.

### Error 2 · TIEMPO DE EJECUCIÓN — quité la limpieza del input y escribí `4,5`

```
=== BOLETÍN (versión con error de ejecución) ===
Nota 1: Traceback (most recent call last):
  File "...\error_2_ejecucion.py", line 8, in <module>
    n1 = float(input("Nota 1: "))
ValueError: could not convert string to float: '4,5'
```

- **Cómo lo detecté:** el programa **sí arrancó** (se ve el encabezado) y se murió a mitad de camino. Esa es la diferencia visible con el error 1.
- **Por qué:** `float()` no sabe leer la coma como separador decimal.
- **Cómo lo arreglé:** es justo lo que ya hace mi `boletin_mejorado.py`: `.replace(",", ".")` antes de convertir, más la validación con `.isdigit()`.

### Error 3 · LÓGICO — le quité los paréntesis al promedio

```
=== BOLETÍN (versión con error lógico) ===
Notas: 1.0 1.0 3.0
Promedio: 3.00
Estado: APROBADO
```

- **Cómo lo detecté:** NO por un mensaje, porque no hay ninguno. Lo cacé con una **prueba de escritorio**: el promedio de 1.0, 1.0 y 3.0 es 5.0/3 = **1.67**, o sea REPROBADO. El programa dice 3.00 y APROBADO.
- **Por qué:** `n1 + n2 + n3 / 3` divide **solo la tercera nota**: 1.0 + 1.0 + 1.0 = 3.0. Precedencia otra vez.
- **Cómo lo arreglé:** `(n1 + n2 + n3) / 3`.
- **Por qué es el peligroso:** este programa pasa a un estudiante que reprobó, se ve perfecto, no se queja, y podría estar corriendo meses antes de que alguien reclame. Elegí datos donde el error da un resultado *creíble* (3.00 parece una nota normal) justo para mostrar eso.

---

## Checkpoint · Nivel final

**1. ¿Cuál de los 3 tipos de error es más peligroso y por qué Python no puede ayudarte con él?**

El **lógico**. Los otros dos hacen ruido: el de sintaxis no deja arrancar y el de ejecución tumba el programa con un traceback que dice qué pasó y dónde. El lógico no hace ruido: el programa corre completo y entrega un resultado incorrecto. Python no puede ayudar porque **no está mal escrito, está mal pensado**. Para Python, `n1 + n2 + n3 / 3` es una expresión perfectamente válida; no tiene forma de saber que yo quería un promedio. La única herramienta contra eso es la prueba de escritorio: ejecutar a mano con datos cuyo resultado ya conozco y comparar.

**2. ¿Cómo se lee un traceback y qué línea tiene la información más útil?**

**De abajo hacia arriba.** La **última línea** es la más importante: dice el tipo de error y la explicación (`ValueError: could not convert string to float: '4,5'`). Después subo a la línea que dice `File ... line N`, que me dice dónde ocurrió, y Python me muestra la línea con una flechita en el punto exacto. Lo de más arriba ("Traceback (most recent call last)") es solo el camino que recorrió el programa hasta romperse.

Y el truco de oro de la guía: si no entiendo el mensaje, lo copio tal cual en un buscador. Ese error ya le salió a miles de personas.

**3. En el bug del promedio, ¿qué regla del Nivel 5 se había violado y cómo se arregla?**

La de **precedencia de operadores**: la división y la multiplicación se ejecutan antes que la suma y la resta, igual que en matemáticas. En `nota1 + nota2 / 2` Python hace primero `nota2 / 2` y después suma. Se arregla con **paréntesis**: `(nota1 + nota2) / 2`. Es la razón por la que el consejo de la guía —"si dudas, usa paréntesis"— no es pereza: los paréntesis cuestan cero y le quitan al lector la obligación de recordar la tabla de precedencias.
