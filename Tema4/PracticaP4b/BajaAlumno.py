from os import system

from MySQL import *

def ejecutarBaja():
    print("Este es el listado de clases disponibles:")
    consultaTotal(conexionDB(), "SELECT * FROM cursos")
    while True:
        #No saldrá del bucle hasta que el ID del curso no sea válido
        try:
            curso = int(input("Introduce el id del curso del alumno(valor entero entre 1 y 6):"))
            if curso < 1 or curso > 6:
                print("El id debe tener un valor entero entre el 1 y el 6")
            else:
                print(f"Este es el listado de alumnos del curso {curso}:")
                filas = consultaTotal(conexionDB(), f"SELECT * FROM alumnos where Curso = {curso}")
                if len(filas) != 0:
                    break
        except ValueError:
            print("El id del curso debe ser un número entero, del 1 al 6")

    while True:
        try:
          IdAlumno = int(input("Introduce el id del alumno:"))
          alumno = consultaSingular(conexionDB(), f"SELECT * FROM alumnos WHERE ID = {IdAlumno}")
          if alumno is None:
              print("El alumno seleccionado no existe")
          else:
              opcion = input("¿Estás seguro? (y/n):").lower()
              match opcion:
                  case "y":
                    break
                  case "n":
                    return
                  case _:
                    break

        except ValueError:
            print("El id del alumno debe ser un número entero")
    exito = DMLFila(conexionDB(),f"DELETE FROM alumnos WHERE ID = (%s)", (IdAlumno,), "DELETE")
    if exito is True:
        DMLFila(conexionDB(),f"DELETE FROM notas WHERE ID_Alumno = (%s)",(IdAlumno,),"DELETE")
    else:
        print("Ha habido un error, no se ha borrado al alumno de la base de datos")