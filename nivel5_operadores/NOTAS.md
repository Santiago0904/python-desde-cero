# Nivel 5 · Operadores

## Ejemplos de la guía

`aritmeticos.py` con a=17, b=5 →
```
Suma:           22
Resta:          12
Multiplicación: 85
División:       3.4
División entera:3
Residuo:        2
Potencia:       289
```

`logicos.py` →
```
False     <- 17 >= 18 and True  ... el and exige que TODO se cumpla
True      <- 17 >= 18 or True   ... al or le basta con uno
False     <- not True
True      <- 3.0 <= 4.2 <= 5.0  ... comparación encadenada
```

`asignacion.py` → `340`. Lo verifiqué a mano:
100 → +50 = 150 → +50 = 200 → −30 = 170 → ×2 = **340**. ✔

## Misión "La Calculadora Total"

### 1. Las 7 operaciones (entrada 17 y 5)

```
--- OPERACIONES CON 17 Y 5 ---
Suma (a + b):                   22
Resta (a - b):                  12
Multiplicación (a*b):           85
División (a / b):              3.4
División entera (//):            3
Residuo (a % b):                 2
Potencia (a ** 2):             289
```

**Verificación a mano, una por una:**

| Operación | A mano | Programa | ✔ |
|---|---|---|---|
| 17 + 5 | 22 | 22 | ✔ |
| 17 − 5 | 12 | 12 | ✔ |
| 17 × 5 | 85 | 85 | ✔ |
| 17 ÷ 5 | 3.4 | 3.4 | ✔ |
| 17 // 5 | 5 cabe 3 veces → 3 | 3 | ✔ |
| 17 % 5 | 3×5=15, sobran 2 → 2 | 2 | ✔ |
| 17² | 17×17 = 289 | 289 | ✔ |

Detalle que confirmé: `//` y `%` son las dos mitades de la misma división.
17 = **3**×5 + **2**, donde 3 es el `//` y 2 es el `%`.

**Caso borde que encontré yo:** si el segundo número es **0**, el programa muere:

```
ZeroDivisionError: division by zero
```

Y muere en la mitad: alcanza a imprimir suma, resta y multiplicación, y revienta
en la división. Todavía no tengo `if` para protegerlo (llega en el Nivel 6), así
que lo dejé anotado en el código y lo arreglo en el proyecto final.

### 2. Detector de números (entrada 12)

```
¿Es par?              True
¿Es múltiplo de 3?    True
¿Está entre 1 y 100?  True
¿Es múltiplo de 5?    False
Si fuera una hora, en reloj de 24h sería la 12
```

Para "está entre 1 y 100" usé la **comparación encadenada** `1 <= numero <= 100`,
que se escribe igual que en matemáticas. En casi cualquier otro lenguaje tocaría
`numero >= 1 and numero <= 100`.

### 3. El filtro de la tienda

```
Producto 1: $120,000, talla M, negro, stock=True
  ¿Cumple? True
Producto 2: $890,000, talla XL, blanco, stock=True
  ¿Cumple? (con paréntesis) False
  ¿Cumple? (SIN paréntesis) True   <-- el bug
```

Mi expresión única:

```python
cumple = (
    50000 <= precio <= 200000
    and talla == "M"
    and (color == "negro" or color == "blanco")
    and hay_stock
)
```

**Lo mejor que saqué de este punto** fue probar la misma expresión sin los
paréntesis del `or`. El producto 2 es carísimo y de otra talla, o sea que NO
cumple nada... y aun así el filtro sin paréntesis dice `True`. ¿Por qué? Porque
`and` se evalúa antes que `or`, entonces Python lee:

```
(precio ok and talla ok and color negro)  or  (color blanco and hay stock)
```

O sea que **cualquier cosa blanca con stock pasa el filtro**, así cueste un
millón. Ese es exactamente el tipo de bug que no lanza ningún error y que solo se
caza probando con datos que uno ya sabe cómo deberían salir.

Moraleja de la guía, ahora comprobada por mí: **ante la duda, paréntesis.**

### 4. Nivel jefe — mis predicciones

| Expresión | Predije | Salió | ¿Acerté? |
|---|---|---|---|
| `10 / 2` | 5.0 | `5.0` | ✔ |
| `10 // 3` | 3 | `3` | ✔ |
| `2 ** 3 ** 2` | 64 | **512** | ✘ |

**Por qué me equivoqué en la tercera.** Yo asumí que se leía de izquierda a
derecha, como la suma y la resta: `(2**3)**2` = `8**2` = 64. Pero la potencia es
el único operador aritmético que **asocia a la derecha**, así que Python lee
`2**(3**2)` = `2**9` = **512**. Lo comprobé poniendo los dos paréntesis a mano en
`mision4_precedencia_jefe.py`:

```
5.0
3
512
¿Se lee (2**3)**2? 64
¿O se lee 2**(3**2)? 512
```

Tiene sentido matemático: en una torre de potencias escrita en papel, primero se
resuelve el exponente de arriba. Pero en código no se ve, y por eso vale más
escribir los paréntesis que confiar en la memoria.

---

## Checkpoint · Nivel 5

**1. Diferencia entre `/`, `//` y `%`, con ejemplos.**

- `/` división normal. **Siempre devuelve float**, aunque sea exacta: `10 / 2` da
  `5.0`, no `5`.
- `//` división entera: se queda con la parte entera y bota los decimales.
  `17 // 5` = `3`.
- `%` módulo: devuelve lo que SOBRA de esa división. `17 % 5` = `2`.

Los tres describen la misma división: 17 entre 5 es 3.4 (`/`), o "3 veces y sobran
2" (`//` y `%`).

**2. ¿Cuál es la diferencia entre `=` y `==`? ¿Por qué es el error más común?**

`=` asigna (guarda un valor en una variable). `==` compara (pregunta si dos
valores son iguales y devuelve True o False). Es el error más común porque en
matemáticas hay un solo símbolo para las dos ideas, y el cerebro lo escribe en
automático. En un `if`, poner uno solo da SyntaxError.

Truco de la guía que me sirvió: **cuando quiero PREGUNTAR, escribo el doble.**

**3. Traduce: `edad >= 18 and (tiene_entrada or es_socio)`**

"Que tenga 18 años o más **y además** que tenga entrada **o** sea socio (con
cualquiera de las dos me basta)."

En palabras de portero de discoteca: ser mayor de edad no es negociable; después,
o traes boleta o estás en la lista.
