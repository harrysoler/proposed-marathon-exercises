def menor_mayor_igual(arr, target):
    izquierda = 0
    derecha = len(arr) - 1
    respuesta = -1

    while izquierda <= derecha:
        mid = (izquierda + derecha) // 2

        if arr[mid] >= target:
            respuesta = arr[mid]
            derecha = mid - 1
        else:
            izquierda = mid + 1

    return respuesta


arr = [2, 5, 7, 10, 15]
target = 6

print(menor_mayor_igual(arr, target))