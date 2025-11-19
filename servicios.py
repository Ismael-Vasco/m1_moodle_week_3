"""
Módulo de servicios para operaciones CRUD y estadísticas del inventario.
Cada producto es un diccionario: {"nombre": str, "precio": float, "cantidad": int}
"""

def add_product(inventary, name, price, quantity):
    """Agrega un producto nuevo al inventario si no existe."""
    if search_product(inventary, name):
        return False
    
    inventary.append({"nombre": name, "precio": price, "cantidad": quantity})
    return True


def list_inventary(inventary):
    """Imprime todos los productos del inventario."""
    if not inventary:
        print('''
    --------------------------------------------------------
                      INVENTARIO VACÍO
    --------------------------------------------------------''')
        return
    for p in inventary:
        print(f'''
    --------------------------------------------------------     
    - {p['nombre']:15}  PRECIO: {p['precio']:.2f} CANTIDAD: {p['cantidad']}
    --------------------------------------------------------''')


def search_product(inventary, name):
    """Busca un producto por nombre y retorna su diccionario o None."""
    for p in inventary:
        if p["nombre"].lower() == name.lower():
            return p
    return None


def update_product(inventary, name, new_price=None, new_quantity=None):
    """Actualiza precio y/o cantidad de un producto existente."""
    prod = search_product(inventary, name)
    if not prod:
        return False
    if new_price is not None:
        prod["precio"] = new_price
    if new_quantity is not None:
        prod["cantidad"] = new_quantity
    return True


def remove_product(inventary, name):
    """Elimina un producto por nombre."""
    prod = search_product(inventary, name)
    if not prod:
        return False
    inventary.remove(prod)
    return True


def calculate_statistics(inventary):
    """Calcula totales y productos destacados."""
    if not inventary:
        return None

    subtotal = lambda p: p["precio"] * p["cantidad"]

    unidades_totales = sum(p["cantidad"] for p in inventary)
    valor_total = sum(subtotal(p) for p in inventary)
    producto_mas_caro = max(inventary, key=lambda p: p["precio"])
    producto_mayor_stock = max(inventary, key=lambda p: p["cantidad"])

    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": producto_mas_caro,
        "producto_mayor_stock": producto_mayor_stock
    }
