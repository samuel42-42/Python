from Repaso.Repaso2.DatosAux import Productos
from Repaso.Repaso2.DatosAux import Ventas

def buscarProducto ():
    while True:
        producto = input("Introduce el nombre del producto:")
        for product in Productos:
            if producto == product["Nombre"]:
                return product
        print("No existe este producto")



def registrarVenta ():
    nombre = input("Introduce el nombre del cliente:")
    while True:
        producto = buscarProducto()
        for product in Productos:
            if producto == product:
                while True:
                    try:
                        unidades = int(input("Introduce el número de unidades:"))
                        if product["Stock"] >= unidades > 0:
                            venta = {"ID":product["ID"],"Cliente":nombre,"Unidades":unidades}
                            print("Se registró la venta")
                            return venta
                        elif product["Stock"] == 0:
                            return None
                        else:
                            print("No hay stock suficiente o has ingresado un número negativo")
                    except ValueError:
                        print("Introduce un número entero")



def anularVenta ():
    nombre = input("Introduce el nombre del cliente:")
    i = 0
    for venta in Ventas:
        if nombre == venta["Cliente"]:
            i = i + 1
            print(f"{i}. "+str(venta))

    while True:
        if i == 0:
            print("El cliente no tiene ventas")
            return None
        try:
            eliminar = int(input("¿Qué venta quieres anular?"))
            j = 0
            for venta in Ventas:
                if nombre == venta["Cliente"]:
                    j = j + 1
                    if eliminar == j:
                        confirmacion = input("¿Quieres anular esta venta?(s/n):").lower()
                        if confirmacion == "s":
                            print("Venta anulada")
                            return venta
                        else:
                            print("La venta no se anuló")
                            return None
            print("No existe esa venta")
        except ValueError:
            print("Debe ser un número entero")
