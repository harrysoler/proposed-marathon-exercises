# 1 Encontrar un número
**Nota**
si mid == target → encontrado
si mid < target → mover izquierda
si mid > target → mover derecha

## Problema
Dado un arreglo **ordenado**, encuentra la posición de un número.
Si el número existe, devuelve su **posición**.
Si no existe, devuelve **-1**.
### Ejemplo
Arreglo
```
[3, 7, 10, 15, 20]
```
Buscar
```
10
```
Resultado
```
2
```
**[Solucion ](Problema1.py)**
---

# Determinar si un número existe

## Problema

Dado un arreglo **ordenado**, determina si un número existe.

Debes devolver:

```
True
```

si existe, o

```
False
```

si no existe.

### Ejemplo

Arreglo

```
[1, 4, 6, 8, 9]
```

Buscar

```
6
```

Resultado

```
True
```
**[Solucion ](Problema2.py)**

---

# Encontrar el número más pequeño mayor o igual

## Problema

Dado un arreglo ordenado, encuentra el **primer número que sea mayor o igual al target**.

### Ejemplo

Arreglo

```
[2, 5, 7, 10, 15]
```

Buscar

```
6
```

Resultado

```
7
```
**[Solucion ](Problema3.py)**


---


# Caso 1 — Encontrar un número en una lista ordenada

## Descripción

Dado un arreglo de números **ordenados de menor a mayor**, debes determinar si un número específico existe en el arreglo utilizando **búsqueda binaria**.

Si el número existe, devuelve **la posición del número en el arreglo**.
Si no existe, devuelve **-1**.

---
## Entrada
1. Un arreglo de números enteros **ordenados**.
2. Un número entero **target** que se desea buscar.
Ejemplo:
```
arr = [2, 5, 8, 12, 16, 23, 38, 56]
target = 23
```
---

## Salida
La posición del número dentro del arreglo.

```
5
```
(Si contamos desde 0)
Si el número no existe:

```
-1
```
---

## Ejemplo 1

Entrada:
```
arr = [1, 3, 5, 7, 9]
target = 7
```
Salida:
```
3
```
---
## Ejemplo 2
Entrada:
```
arr = [4, 8, 15, 16, 23, 42]
target = 10
```
Salida:
```
-1
```
---
## Pista
En cada paso debes:
1. Encontrar el **elemento del medio**.
2. Compararlo con el número buscado.
3. Decidir si continúas buscando en la **mitad izquierda o derecha**.
---
**[Solucion ](Caso1.py)**

---

# Caso 2 — Encontrar la primera aparición

## Descripción

Dado un arreglo de números **ordenados de menor a mayor**, algunos números pueden **repetirse**.

Tu tarea es encontrar la **primera posición donde aparece un número específico** utilizando **búsqueda binaria**.

Si el número no existe en el arreglo, debes devolver **-1**.

---

## Entrada
Un arreglo ordenado y un número objetivo.
Ejemplo:
```
arr = [1, 2, 2, 2, 4, 5, 7]
target = 2
```
---
## Salida
La **primera posición** donde aparece el número.
```
1
```
Porque el primer `2` aparece en la posición **1**.

---

## Ejemplo 1

Entrada:

```
arr = [3, 5, 5, 5, 8, 10]
target = 5
```
Salida:

```
1
```

---

## Ejemplo 2

Entrada:

```
arr = [1, 4, 6, 9, 12]
target = 7
```

Salida:

```
-1
```

---

## Pista

Cuando encuentres el número:

* **no te detengas inmediatamente**
* sigue buscando en la **mitad izquierda** para verificar si existe una aparición anterior.

---

**[Solucion ](Caso2.py)**
