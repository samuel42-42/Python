from AltaAlumno import ejecutarAlta
from BajaAlumno import ejecutarBaja

"""
Esta clase no cuenta con conexión a base de datos,
solo desvía a las otras clases que sí conectan con BBDD
mediante la selección de opciones
"""

def menu():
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
                print("Placeholder")
            case "4":
                print("Placeholder")
            case "":
                break
            case _:
                print("La opción de menú no es válida")
menu()