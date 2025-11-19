from servicios import *
from archivos import *

# ------------------ PEDIR VALORES REPETIDOS
def request_float(msg):
    while True:
        try:
            v = float(input(msg))
            if v < 0:
                print("Debe ser un número no negativo.")
                continue
            return v
        except:
            print("Entrada inválida.")

def request_int(msg):
    while True:
        try:
            v = int(input(msg))
            if v < 0:
                print("Debe ser un número no negativo.")
                continue
            return v
        except:
            print("Entrada inválida.")

# ------------------ MENU -----------------------------------
def menu():
    print('''
    -------------------- MENÚ PRINCIPAL --------------------
        
        1. Agregar producto
        2. Mostrar inventario
        3. Buscar producto
        4. Actualizar producto
        5. Eliminar producto
        6. Estadísticas
        7. Guardar CSV
        8. Cargar CSV
        9. Salir
    --------------------------------------------------------
    ''')
    option = request_int("SELECCIONA UNA OPCION: \n")
    return option

# ------------------ PRODUCT FUNCIONES
def add(inventary):
    name = input("NOMBRE DEL PRODUCTO: ")
    price = request_float("PRECIO: ")
    quantity = request_int("CANTIDAD: ")

    added = add_product(inventary, name, price, quantity)

    print('''
    --------------------------------------------------------
                   PRODUCTO AÑADIDO CON ÉXITO
    --------------------------------------------------------
    ''' if added else '''
    --------------------------------------------------------
                    EL PRODUCTO YA EXISTE
    --------------------------------------------------------''')

def show_inventary(inventary):
    list_inventary(inventary)

def search(inventary):
    name = input("Nombre a buscar: ")
    prod = search_product(inventary, name)

    print(f'''
    --------------------------------------------------------
                        DESCRIPCIÓN
    --------------------------------------------------------
          PRODUCTO: {prod['nombre']}
          PRECIO: {prod['precio']}
          CANTIDAD: {prod['cantidad']}
    --------------------------------------------------------
    ''' if prod else '''
    --------------------------------------------------------
                   PRODUCTO NO ENCONTRADO
    --------------------------------------------------------''')

def update(inventary):
    name = input("Producto a actualizar: ")
    prod = search_product(inventary, name)

    if not prod:
        print('''
    --------------------------------------------------------
                    EL PRODUCTO NO EXISTE
    --------------------------------------------------------''')
        return

    new_price = request_float("Nuevo precio: ")
    new_quantity = request_int("Nueva cantidad: ")

    update_product(inventary, name, new_price, new_quantity)

    print('''
    --------------------------------------------------------
                  PRODUCTO ACTUALIZADO CON EXITO
    --------------------------------------------------------''')

def remove(inventary):
    name = input("Nombre del producto a ELIMINAR: ")
    if remove_product(inventary, name):
        print('''
    --------------------------------------------------------
                        PRODUCTO ELIMINADO
    --------------------------------------------------------''')
    else:
        print('''
    --------------------------------------------------------
                      PRODUCTO NO ENCONTRADO
    --------------------------------------------------------''')

def statistics(inventary):
    sta = calculate_statistics(inventary)

    if not sta:
        print('''
    --------------------------------------------------------
                       INVENTARIO VACÍO
    --------------------------------------------------------''')
        return
    
    print(f'''
    --------------------------------------------------------
                  ESTADISTICAS DEL INVENTARIO
    --------------------------------------------------------
            UNIDADES TOTALES: {sta["unidades_totales"]}
            VALOR TOTAL: {sta["valor_total"]}
            PRODUCTO MÁS CARO: {sta["producto_mas_caro"]["nombre"]}
            PRODUCTO MAYOR STOCK: {sta["producto_mayor_stock"]["nombre"]}   
    --------------------------------------------------------''')

def save(inventary):
    path = input("Ruta para guardar CSV: \n")
    save_csv(inventary, path)

def upload(inventary):
    path = input("Ruta del CSV a cargar: ")
    products, errors = upload_csv(path)

    if products is None:
        print('''
    --------------------------------------------------------
                       ERROR AL LEER CSV
    --------------------------------------------------------''')
        return

    print(f'''
    --------------------------------------------------------
        SE CARGARON: {len(products)} PRODUCTOS.
        FILAS INVÁLIDAS: {errors}
    --------------------------------------------------------''')

    while True:
        option = request_int('''
    --------------------------------------------------------
                1: SOBREESCRIBIR INVENTARIO ACTUAL
                2: FUSIONAR CON INVENTARIO ACTUAL
    --------------------------------------------------------\n''')
        if option in (1, 2):
            break

    if option == 1:
        inventary.clear()
        inventary.extend(products)
        print('''
    --------------------------------------------------------
                    INVENTARIO REEMPLAZADO
    --------------------------------------------------------''')

    elif option == 2:
        print('''
    --------------------------------------------------------
                    FUSIONANDO INVENTARIOS
    --------------------------------------------------------''')
        
        for p in products:
            existing = search_product(inventary, p["nombre"])
            if existing:
                existing["cantidad"] += p["cantidad"]
                existing["precio"] = p["precio"]
            else:
                inventary.append(p)

        print('''
    --------------------------------------------------------
                       FUSIÓN COMPLETA
    --------------------------------------------------------''')

# ------------------ MAIN FUNCTION --------------------------
def main():
    inventary = []
    while True:
        option = menu()

        match option:
            case 1: add(inventary)
            case 2: show_inventary(inventary)
            case 3: search(inventary)
            case 4: update(inventary)
            case 5: remove(inventary)
            case 6: statistics(inventary)
            case 7: save(inventary)
            case 8: upload(inventary)
            case 9:
                print('''
    --------------------------------------------------------
                        FUE UN PLACER
    --------------------------------------------------------''')
                break
            case _:
                print('''
    --------------------------------------------------------
                    INGRESA UN VALOR CORRECTO
    --------------------------------------------------------''')

main()
