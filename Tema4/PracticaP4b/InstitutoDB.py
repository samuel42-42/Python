"""
Esta clase no cuenta con conexión a base de datos,
solo desvía a las otras clases que sí conectan con BBDD
mediante la selección de opciones.

Se podría considerar a InsitutoDB como un main que ejecuta los métodos
de las demás clases.
"""

from AltaAlumno import ejecutarAlta
from BajaAlumno import ejecutarBaja
from ModificarNotas import ejecutarModificacion
from MostrarNotas import mostrar


def menu():
    """
    El menú que maneja los demás módulos de la práctica
    """
    while True:
        print("Menú")
        print("1-Dar de alta un alumno")
        print("2-Dar de baja un alumno")
        print("3-Modificar las notas de un alumno")
        print("4-Informe de notas de todos los alumnos")
        print("Enter vacío para salir")
        opcion = input("Introduce la opción de menú:")
        match opcion:
            case "1":
                ejecutarAlta()
            case "2":
                ejecutarBaja()
            case "3":
                ejecutarModificacion()
            case "4":
                mostrar()
            case "":
                break
            case _:
                print("La opción de menú no es válida")
if __name__ == "__main__":
    menu()