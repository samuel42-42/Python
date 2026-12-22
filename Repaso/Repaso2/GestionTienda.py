from Repaso.Repaso2.DatosAux import Ventas, Productos
from Repaso.Repaso2.TiendasFunc import anularVenta, registrarVenta


def menu():
    while True:
        print("Menú")
        print("1. Registrar una venta")
        print("2. Anular una venta")
        print("3. Mostar inventario")
        print("4. Resumen de ventas")
        print("5. Salir")
        opcion = input("Introduce la opción:")
        match opcion:
            case "1":

                venta = registrarVenta()
                if venta is None:
                    print("No quedan unidades de este producto")
                else:
                    Productos[venta["ID"]]["Stock"] -= venta["Unidades"]
                    Ventas.append(venta)
            case "2":
                venta = anularVenta()
                if venta is not None:
                    Productos[venta["ID"]]["Stock"] += venta["Unidades"]
                    Ventas.remove(venta)
            case "3":
                print(f"ID - {"Nombre":^30} - Precio - Stock")
                for producto in Productos:
                    print(f"{producto["ID"]:>02} | {producto["Nombre"]:<30} | {producto["Precio"]:^6.2f} | {producto["Stock"]:>5}")
            case "4":
                print(f"{"Nombre":<30} - Unidades Vendidas - Total(€)")
                productos = {}
                for venta in Ventas:
                    if venta["ID"] in productos:
                        productos[venta["ID"]] += venta["Unidades"]
                    else:
                        productos[venta["ID"]] = venta["Unidades"]
                for producto, unidades in productos.items():
                    print(f"{Productos[producto]["Nombre"]:<30} | {unidades:<17} | {str(Productos[producto]["Precio"] * unidades) + "€":<7}")
            case "5":
                print("Saliendo...")
                break
            case _:
                print("La opción es inválida")

menu()