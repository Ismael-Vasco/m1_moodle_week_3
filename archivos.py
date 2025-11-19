"""
Módulo para guardar y cargar inventarios CSV con validaciones y manejo de errores.
"""
import csv


def save_csv(inventary, path, includ_header=True):
    """Guarda el inventario en un archivo CSV."""
    if not inventary:
        print('''
    --------------------------------------------------------
                       INVENTARIO VACÍO
    --------------------------------------------------------''')
        return False
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            if includ_header:
                writer.writerow(["nombre", "precio", "cantidad"])
            for p in inventary:
                writer.writerow([p["nombre"], p["precio"], p["cantidad"]])
        print(f'''
    --------------------------------------------------------
                    INVENTARIO GUARDADO EN:
                {path}
    --------------------------------------------------------''')
        return True
    except PermissionError:
        print("\nError: no hay permisos para escribir en la ruta indicada.\n")
    except Exception as e:
        print(f"\nError inesperado: {e}\n")
    return False


def upload_csv(path):
    """Carga un CSV validado y retorna una lista de productos."""
    products = []
    errors = 0

    try:
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header = next(reader, None)

            if header != ["nombre", "precio", "cantidad"]:
                print("Error: encabezado CSV inválido.")
                return None, 0

            for row in reader:
                if len(row) != 3:
                    errors += 1
                    continue
                name, price, quantity = row
                try:
                    price = float(price)
                    quantity = int(quantity)
                    if price < 0 or quantity < 0:
                        errors += 1
                        continue
                    products.append({"nombre": name, "precio": price, "cantidad": quantity})
                except:
                    errors += 1

        return products, errors

    except FileNotFoundError:
        print("Error: archivo no encontrado.")
    except UnicodeDecodeError:
        print("Error: el archivo no tiene codificación UTF-8 válida.")
    except Exception as e:
        print(f"Error inesperado: {e}")

    return None, 0
