# busqueda.py

def busqueda_binaria_iteractiva(arr, elemento):
    izq = 0
    der = len(arr) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if arr[medio] == elemento:
            return medio
        elif arr[medio] < elemento:
            izq = medio + 1
        else:
            der = medio - 1
    return -1

def busqueda_binaria_recursiva(arr, elemento, izq=0, der=None):
    if der is None:
        der = len(arr) - 1
    if izq > der:
        return -1
    medio = (izq + der) // 2
    if arr[medio] == elemento:
        return medio
    elif arr[medio] < elemento:
        return busqueda_binaria_recursiva(arr, elemento, medio + 1, der)
    else:
        return busqueda_binaria_recursiva(arr, elemento, izq, medio - 1)