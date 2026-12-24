"""
La clase AltaAlumno permite dar de alta un alumno en un curso de la base de datos.
Añadirá por defecto 0 en las notas de todos los módulos asociados al curso del alumno.
"""
from MySQL import *

def ejecutarAlta():
    """
    El método :meth:`ejecutarAlta`, pedirá los datos del alumno(Nombre, Apellido, correo, Curso)
    y lo insertará en la base de datos.
    Además, instanciará una nota en la tabla notas (con su nota '0' por defecto) por módulo que haya en el curso.
    """
    print("Este es el listado de clases disponibles:")
    consultaTotal(conexionDB(), "SELECT * FROM cursos",True)

    # Identifica si ya hay un alumno con nombre y apellidos igual al que se intenta introducir
    # Si la consulta da resultados, pedirá introducir los datos de nuevo porque el alumno ya existe en la BD
    while True:
        nombre = input("Introduce el nombre del alumno:")
        apellido = input("Introduce el apellido del alumno:")
        fila = consultaSingular(conexionDB(), f"SELECT * FROM alumnos WHERE Nombre = '{nombre}' AND Apellidos = '{apellido}'")
        if fila is not None:
            print("El alumno ya existe en la BD, prueba de nuevo")
        else:
            print("El alumno es correcto")
            break

    correo = input("Introduce el correo del alumno:")
    while True:
        #No saldrá del bucle hasta que el ID del curso no sea válido
        try:
            curso = int(input("Introduce el id del curso del alumno(valor entero entre 1 y 6):"))
            if curso < 1 or curso > 6:
                print("El id debe tener un valor entero entre el 1 y el 6")
            else:
                break
        except ValueError:
            print("El id del curso debe ser un número entero, del 1 al 6")

    #Se inserta al alumno a la base de datos
    exito = DMLFila(conexionDB(),"INSERT INTO alumnos (Nombre, Apellidos, Correo, Curso) VALUES (%s, %s, %s, %s)",
         (nombre,apellido,correo,curso),"INSERT")

    #Buscará el alumno recién insertado e irá introduciendo sus notas a la base de datos solo si el mismo se ha insertado correctamente.
    if exito is True:
        alumno = consultaSingular(conexionDB(),f"SELECT * FROM alumnos WHERE Nombre = '{nombre}' AND Apellidos = '{apellido}'")
        print("-------- Módulos del alumno --------")
        filas = consultaTotal(conexionDB(),f"SELECT * FROM modulos where id_curso = {curso}",True)
        print("------------------------------------")
        for fila in filas:
            # Alumno[0] da el ID del alumno y fila[0] da el ID del módulo
            DMLFila(conexionDB(),f"INSERT INTO notas VALUES (%s, %s, %s, %s)",(alumno[0],fila[0],0,curso),"INSERT")
