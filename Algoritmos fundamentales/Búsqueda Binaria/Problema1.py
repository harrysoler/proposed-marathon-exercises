def busqueda_binaria(arreglo, numero):
    izquierda = 0
    derecha = len(arreglo) - 1

    while izquierda <= derecha:
        mitad = (izquierda + derecha) // 2

        if arreglo[mitad] == numero:
            return mitad

        elif arreglo[mitad] < numero:
            izquierda = mitad + 1

        else:
            derecha = mitad - 1

    return -1


arreglo = [3, 7, 10, 15, 20]
numero = 10
resultado = busqueda_binaria(arreglo, numero)
print(resultado)