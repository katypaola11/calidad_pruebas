# main.py - Catálogo de Teléfonos

catalogo = [
    {"id": 1, "nombre": "iPhone 14",     "marca": "Apple",   "precio": 899},
    {"id": 2, "nombre": "Galaxy S23",    "marca": "Samsung", "precio": 799},
    {"id": 3, "nombre": "Redmi Note 12", "marca": "Xiaomi",  "precio": 249},
    {"id": 4, "nombre": "Pixel 7",       "marca": "Google",  "precio": 599},
    {"id": 5, "nombre": "OnePlus 11",    "marca": "OnePlus", "precio": 699},
]

def obtener_catalogo():
    return catalogo

def filtrar_por_precio(precio_max):
    if type(precio_max) != int:
        raise TypeError("El precio debe ser un número entero")
    if precio_max < 0:
        raise ValueError("El precio no puede ser negativo")
    return [p for p in catalogo if p["precio"] <= precio_max]

def agregar_al_carrito(producto):
    if not producto:
        raise ValueError("El producto no puede estar vacío")
    raise CarritoNoDisponibleError("Carrito no disponible")

class CarritoNoDisponibleError(Exception):
    pass