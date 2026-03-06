# test_main.py - Pruebas del Catálogo de Teléfonos
import pytest
from main import obtener_catalogo, filtrar_por_precio, agregar_al_carrito, CarritoNoDisponibleError


def test_catalogo_tiene_cinco_productos():
    assert len(obtener_catalogo()) == 5


def test_filtrar_por_precio():
    assert len(filtrar_por_precio(300)) == 1


def test_carrito_no_disponible():
    producto = {"id": 1, "nombre": "iPhone 14", "precio": 899}
    with pytest.raises(CarritoNoDisponibleError):
        agregar_al_carrito(producto)


def test_filtrar_precio_negativo_lanza_error():
    with pytest.raises(ValueError):
        filtrar_por_precio(-100)