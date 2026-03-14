<p align="center">
  <img src="C:\Users\zanyllect68\Documents\SEMILLERO\proposed-marathon-exercises\Img\banner.png](https://github.com/Zanyllect68/proposed-marathon-exercises/blob/main/Img/banner.png)" alt="Semillero Veritate Software - Algoritmos Fundamentales" width="100%">
</p>

# Algoritmos Fundamentales

Este documento explica brevemente algunos **algoritmos y técnicas fundamentales** utilizados en programación competitiva y resolución de problemas.

---

# 1. Búsqueda Binaria (Binary Search)

La **búsqueda binaria** es un algoritmo utilizado para encontrar un elemento dentro de una lista **ordenada**.
En lugar de revisar todos los elementos uno por uno, el algoritmo divide repetidamente el espacio de búsqueda en dos partes.

Primero compara el elemento del **medio** con el valor que se busca.

* Si el valor es igual, el elemento fue encontrado.
* Si el valor buscado es menor, la búsqueda continúa en la **mitad izquierda**.
* Si es mayor, la búsqueda continúa en la **mitad derecha**.

Este proceso se repite hasta encontrar el elemento o hasta que ya no queden elementos por revisar.

Su principal ventaja es su eficiencia, ya que reduce el número de comparaciones de forma logarítmica.

---
[Ejemplos de código →](Búsqueda%20Binaria/README.md)


# 2. Two Pointers

La técnica de **Two Pointers** consiste en usar **dos índices o punteros** que recorren una estructura de datos al mismo tiempo.

Generalmente uno comienza al inicio del arreglo y el otro al final, aunque también pueden moverse en la misma dirección.

El objetivo es **reducir la cantidad de comparaciones** y evitar usar bucles anidados que aumentarían la complejidad del algoritmo.

Esta técnica es muy útil para:

* Encontrar pares de números
* Procesar arreglos ordenados
* Eliminar duplicados
* Comparar elementos desde diferentes posiciones

---

# 3. Sliding Window

La técnica de **Sliding Window** se utiliza para trabajar con **subarreglos o subcadenas** dentro de una estructura de datos.

En lugar de recalcular valores desde cero para cada subarreglo posible, el algoritmo mantiene una **ventana de elementos** que se va desplazando a lo largo del arreglo.

Cuando la ventana se mueve:

* Se agrega el nuevo elemento que entra en la ventana.
* Se elimina el elemento que sale de la ventana.

Esto permite resolver problemas relacionados con rangos o segmentos de manera mucho más eficiente.

Se utiliza comúnmente para:

* Subcadenas en strings
* Subarreglos con ciertas propiedades
* Problemas de optimización

---

# 4. Recursión

La **recursión** es una técnica donde una función se llama a sí misma para resolver un problema.

La idea principal es dividir un problema grande en **subproblemas más pequeños del mismo tipo**.

Una función recursiva tiene dos partes importantes:

1. **Caso base**: condición que detiene la recursión.
2. **Llamada recursiva**: llamada a la misma función con un problema más pequeño.

La recursión es especialmente útil en problemas que tienen una estructura repetitiva o jerárquica, como árboles o divisiones sucesivas del problema.

---

# 5. Backtracking

El **backtracking** es una técnica algorítmica que se utiliza para explorar **todas las posibles soluciones** de un problema.

El algoritmo construye soluciones paso a paso y, si en algún momento se determina que una solución parcial **no puede conducir a una solución válida**, el algoritmo retrocede y prueba otra opción.

Este proceso se repite hasta encontrar todas las soluciones posibles o hasta encontrar una solución válida.

El backtracking se utiliza comúnmente en problemas como:

* Generación de combinaciones
* Permutaciones
* Sudoku
* Problemas de búsqueda exhaustiva

---
