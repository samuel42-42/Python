"""
La clase BajaAlumno es una permite dar de baja a un alumno de la base de datos.
Borrará todos sus registros de notas al ser eliminado.
"""
from MySQL import *

def ejecutarBaja():
    """
    El método :meth:`ejecutarBaja`, pedirá los datos del alumno(Nombre, Apellido, correo, Curso),
    buscará las notas del alumno y borrará todos los registros asociados al alumno además de al mimso
    """
    print("Este es el listado de clases disponibles:")
    consultaTotal(conexionDB(), "SELECT * FROM cursos",True)
    while True:
        #No saldrá del bucle hasta que el ID del curso no sea válido
        try:
            curso = int(input("Introduce el id del curso del alumno(valor entero entre 1 y 6):"))
            if curso < 1 or curso > 6:
                print("El id debe tener un valor entero entre el 1 y el 6")
            else:
                print(f"Este es el listado de alumnos del curso {curso}:")
                filas = consultaTotal(conexionDB(), f"SELECT * FROM alumnos where Curso = {curso}",True)
                if len(filas) != 0:
                    break
        except ValueError:
            print("El id del curso debe ser un número entero, del 1 al 6")

    while True:
        try:
          IdAlumno = int(input("Introduce el id del alumno:"))
          alumno = consultaSingular(conexionDB(), f"SELECT * FROM alumnos WHERE ID = {IdAlumno} AND Curso = {curso}")
          if alumno is None:
              print("El alumno seleccionado no existe en este curso")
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