# test_main.py
import pytest
from busqueda import busqueda_binaria_iteractiva, busqueda_binaria_recursiva
from ordenamiento import ordenamiento_burbuja


#3 pruebas de búsqueda binaria

def test_busqueda_binaria_iteractiva_encuentra_elemento():
    arr = [5, 10, 20, 80, 90]
    assert busqueda_binaria_iteractiva(arr, 10) == 1

def test_busqueda_binaria_iteractiva_no_encuentra_elemento():
    arr = [5, 10, 20, 80, 90]
    assert busqueda_binaria_iteractiva(arr, 999) == -1

def test_busqueda_binaria_recursiva_encuentra_elemento():
    arr = [5, 10, 20, 80, 90]
    assert busqueda_binaria_recursiva(arr, 20) == 2


#pruebas de ordenamiento burbuja

def test_burbuja_ordena_lista():
    arr = [64, 34, 25, 12, 22]
    assert ordenamiento_burbuja(arr) == [12, 22, 25, 34, 64]

def test_burbuja_lista_ya_ordenada():
    arr = [1, 2, 3, 4, 5]
    assert ordenamiento_burbuja(arr) == [1, 2, 3, 4, 5]

def test_burbuja_lista_un_elemento():
    arr = [42]
    assert ordenamiento_burbuja(arr) == [42]