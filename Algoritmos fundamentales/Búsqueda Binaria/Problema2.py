def busqueda_binaria(arreglo, numero):
    izquierda = 0
    derecha = len(arreglo) - 1
    while izquierda <= derecha:
        mitad = (izquierda + derecha) // 2

        if arreglo[mitad] == numero:
            return True

        elif arreglo[mitad] < numero:
            izquierda = mitad + 1

        else:
            derecha = mitad - 1

    return False


arreglo = [1, 4, 6, 8, 9]

numero = 4
resultado = busqueda_binaria(arreglo , numero)
print(resultado)