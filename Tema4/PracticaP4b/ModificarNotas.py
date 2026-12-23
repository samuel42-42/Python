"""
La clase ModificarNotas permite modificar la nota de la asignatura de un alumno
de una clase concreta.

La nota mínima es 1.0 y la máxima 10.0.
"""

from MySQL import *

def ejecutarModificacion():
    """
    El método :meth:`ejecutarModificacion`, permite modificar la nota
    de un módulo del alumno seleccionado. Tras cambiar una nota una vez,
    se le preguntará al usuario si quiere cambiar el alumno. Cada vez
    que se cambie una nota, se pregunta al usuario si quiere seguir modificando
    más notas del alumno.
    """
    datosIngresados = False

    while True:
        if datosIngresados is False:
            print("Este es el listado de clases:")
            consultaTotal(conexionDB(),"SELECT * FROM cursos;",True)

            #Obtención Curso
            while True:
                try:
                    curso = int(input("Introduce el id del curso del alumno(valor entero entre 1 y 6):"))
                    if curso < 1 or curso > 6:
                        print("El id debe tener un valor entero entre el 1 y el 6")
                    else:
                        break
                except ValueError:
                    print("El id del curso debe ser un número entero, del 1 al 6")

            clase = consultaSingular(conexionDB(),f"SELECT Ciclo, numCurso FROM cursos WHERE ID = {curso}")
            print(f"Este es el listado de alumnos de la clase {clase[1]}{clase[0]}:")
            alumnos = consultaTotal(conexionDB(),f"SELECT * FROM alumnos WHERE Curso = {curso}",True)
            if len(alumnos) == 0:
                print("No hay alumnos, busca en otra clase")
                return

            #Obtención alumno
            while True:
                try:
                    alumno = int(input("Selecciona el ID del alumno:"))
                    consulta = consultaSingular(conexionDB(),f"SELECT * FROM alumnos WHERE ID = {alumno} AND Curso = {curso}")

                    if consulta is None:
                        print("No existe ese alumno en el curso, prueba de nuevo")
                    else:
                        break
                except ValueError:
                    print("El ID debe ser un número entero")
        else:
            match input("¿Deseas cambiar de alumno? y/n [n]:").lower():
                case "y":
                    datosIngresados = False
                    continue
                case "n":
                    print("Se continua con el mismo alumno")
                case _:
                    print("Se continua con el mismo alumno")

        print(f"Este es el listado de módulos de la clase {clase[1]}{clase[0]}:")
        consultaTotal(conexionDB(),f"SELECT * FROM modulos WHERE id_curso = {curso};",True)

        #Obtención módulo
        while True:
            try:
                modulo = int(input("Selecciona el ID del módulo:"))
                consulta = consultaSingular(conexionDB(),f"SELECT * FROM modulos WHERE ID = {modulo} AND id_curso = {curso}")

                if consulta is None:
                    print("No existe ese módulo en el curso, prueba de nuevo")
                else:
                    break
            except ValueError:
                print("El ID debe ser un número entero")

        nota = consultaSingular(conexionDB(),f"SELECT * FROM notas WHERE ID_Alumno = {alumno} AND ID_MODULO = {modulo} AND id_curso = {curso}")
        if nota[2] == 0:
            # nota[2] hace referencia al valor de la nota de la tabla notas
            # consulta[2] da el nombre corto del módulo seleccionado
            print(f"La nota actual del módulo '{consulta[2]}' no tiene un valor establecido")
        else:
            print(f"Esta es la nota actual del módulo '{consulta[2]}': {nota[2]}")

        #Aplicación de la nueva nota
        while True:
            try:
                notaAplicar = float(input("Introduce la nueva nota del alumno:"))
                if notaAplicar < 1.0 or notaAplicar > 10.0:
                    print("La nota no es válida, debe ser un número entre 1 y 10")
                else:
                    break
            except ValueError:
                print("La nota debe ser un número")
        #Todos los parámetros son ints, 1 una nota y 3 ID (alumno, módulo, curso)
        exito = DMLFila(conexionDB(),f"UPDATE notas SET Nota = %s WHERE ID_Alumno = %s AND ID_Modulo = %s AND id_curso = %s;",
                (notaAplicar,alumno,modulo,curso),"UPDATE")
        if exito is True:
            print("Éxito al modificar la nota")
            datosIngresados = True
            match input("¿Quieres continuar con la modificación de notas de alumnos? y/n [n]:").lower():
                case "y":
                    continue
                case "n":
                    break
                case _:
                    break
