def busqueda_binaria(arr,target):
    left = 0 
    right = len(arr) - 1
    pos = -1
    contador = 0 
    while left <= right:
        mid = (left + right) // 2 
        if arr[mid] == target:
            pos = mid
            contador += 1
            return mid - 1
        elif arr[mid] < target:
            left = mid + 1 
        else:
            right = mid - 1 
    return pos

arr = [1, 2, 2, 2, 4, 5]
target = 2

result = busqueda_binaria(arr, target)

print(result)

