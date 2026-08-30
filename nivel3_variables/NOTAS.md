# Nivel 3 · Variables y tipos de datos

## Ejemplos de la guía

`variables.py` →
```
Sofía 17 4.35 True
Ahora tiene 18
```
Lo importante del final: al asignar `edad = 18`, el 17 **desapareció**. No quedó
guardado en ningún lado. En una caja cabe un solo valor a la vez.

`tipos.py` →
```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

`tipado.py` (rompe a propósito) →
```
Traceback (most recent call last):
  File "...\tipado.py", line 10, in <module>
    print(edad + texto)   # ¡ERROR!
          ~~~~~^~~~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```
Fíjate en la línea de `~~~~~^~~~~~~`: Python subraya la operación exacta que falló
y el `^` apunta al `+` culpable. Eso no lo hacía en versiones viejas.

## Misión "Tu ficha de personaje"

### 1. Seis variables y sus tipos

```
--- FICHA DE PERSONAJE ---
Santiago Bustos 19 1.75 True Minecraft 6.5

--- TIPO DE CADA UNA ---
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
<class 'str'>
<class 'float'>
```
Los cuatro tipos están cubiertos: `str` (nombre, videojuego), `int` (edad),
`float` (estatura, horas de sueño), `bool` (tiene_mascota).

### 2. Tres nombres malos y sus versiones buenas

| Malo | Bueno | Por qué el segundo es mejor |
|---|---|---|
| `n` | `nombre_completo` | `n` puede ser nombre, número, nota o nada. Con una sola letra tengo que leer todo el programa para saber qué guarda. El nombre bueno se explica solo. |
| `dato1` | `promedio_final` | `dato1` solo me dice que es el primero de una lista mental que ya olvidé. Si mañana agrego `dato2` y `dato3`, nadie va a saber cuál era cuál. |
| `x` | `precio_con_iva` | `x` viene de matemáticas, donde es la incógnita. En un programa nada debería ser incógnita: el que lee el código tiene que saber qué hay adentro sin ejecutarlo. |

Regla que me llevo: **el nombre debe permitir leer la línea en voz alta y que se
entienda.** `if x > 3.0:` no dice nada; `if promedio_final > NOTA_MINIMA:` es casi
una frase en español.

### 3. El TypeError provocado y arreglado

Provocado: `print("Tengo " + edad + " años")` con `edad = 19` (int).
Está comentado en el archivo; al descomentarlo sale el `TypeError` de arriba.

Arreglado de las dos formas:
```
Tengo 19 años
Tengo 19 años
```

**Por qué Python se queja, con mis palabras:** el signo `+` no significa siempre
lo mismo. Entre números significa "sumar"; entre textos significa "pegar"
(concatenar). Cuando le pongo un texto de un lado y un número del otro, Python no
tiene forma de saber cuál de las dos cosas quiero, y **prefiere avisarme antes que
adivinar**. Es tipado *fuerte*: no me convierte los tipos a mis espaldas.
La solución es decírselo yo, explícitamente, con `str(edad)`.

### 4. Nivel jefe — el misterio de 0.1 + 0.2

```
0.30000000000000004
0.3
False
```

**Qué hace `round()`:** recibe un número y la cantidad de decimales que quiero, y
devuelve el número redondeado a esa cantidad. `round(0.1 + 0.2, 2)` → `0.3`.

**Por qué resuelve el problema pero no lo elimina:** el problema no es de Python,
es de cómo la máquina guarda los decimales. En binario, 0.1 no tiene
representación exacta (igual que 1/3 no se puede escribir exacto en decimal:
0.3333...). Así que la suma da un número con basurita en el decimal 17.
`round()` **no arregla la suma**: recorta el resultado para mostrarlo bonito.
La basurita seguía ahí antes de redondear, y por eso la tercera línea imprime
`False`: `0.1 + 0.2 == 0.3` es falso aunque los ojos digan que sí.

Conclusión práctica que me llevo: **nunca comparar dos floats con `==`**. Si tengo
que hacerlo, comparo con un margen o redondeo los dos lados primero. Y para
dinero, no usar float (los bancos guardan los centavos como enteros).

---

## Checkpoint · Nivel 3

**1. ¿Qué hace exactamente el signo `=` y por qué es incorrecto leerlo como "igual"?**

Guarda: toma el valor de la derecha y lo mete en la caja de la izquierda. Se lee
de derecha a izquierda. Leerlo como "igual" me llevaría a pensar que
`puntos = puntos + 10` es una ecuación imposible (¿cómo va a ser algo igual a sí
mismo más diez?). Leído bien es obvio: "calcula puntos + 10 y guarda eso en
puntos". Además, para preguntar si dos cosas son iguales existe otro operador,
`==`, que sí compara.

**2. Los 4 tipos básicos, con ejemplo y trampa.**

| Tipo | Ejemplo | Trampa |
|---|---|---|
| `int` | `19` | Sin decimales y sin puntos de miles: `1000000`, no `1.000.000`. |
| `float` | `1.75` | Se usa PUNTO decimal, nunca coma. `4.5` sí, `4,5` no (eso Python lo lee como dos valores). |
| `str` | `"19"` | `"19"` entre comillas es TEXTO, no número. No se le puede sumar. |
| `bool` | `True` | Siempre con mayúscula inicial. `true` en minúscula da NameError. |

**3. ¿Qué significa que Python sea de tipado dinámico pero fuerte?**

- **Dinámico:** no declaro el tipo y una misma variable puede cambiar de tipo.
  `dato = 17` y después `dato = "hola"` y Python tan tranquilo.
- **Fuerte:** pero no mezcla tipos por su cuenta. `17 + "años"` no lo resuelve
  inventando; lanza TypeError.

O sea: es flexible con lo que guardo en la caja, pero estricto con lo que hago
entre cajas distintas. Otros lenguajes (JavaScript, por ejemplo) son dinámicos
pero *débiles*: ahí `17 + "años"` daría `"17años"` sin avisar, y ese silencio es
peor, porque el error aparece diez pasos después y no se sabe de dónde vino.
