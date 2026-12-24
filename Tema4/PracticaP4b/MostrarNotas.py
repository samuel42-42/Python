"""
La clase MostrarNotas muestra las notas de todos los módulos de los alumnos de una clase determinada,
su formato se asemeja al formato de tablas MySQL.

Ejemplo de muestra:

+--------+--------------------+------+------+------+------+------+------+------+------+------+------+
| 2º DAM | Alumno             | ING  | PeP  | A.D  | D.I  | PMDM | PSP  | SGE  | DIG  | SOST | IPE2 |
+--------+--------------------+------+------+------+------+------+------+------+------+------+------+
| 000001 | Jesús Izquierdo    | 9.00 | 2.50 | (NA) | (NA) | (NA) | (NA) | 3.00 | (NA) | (NA) | (NA) |
+--------+--------------------+------+------+------+------+------+------+------+------+------+------+
| 000002 | Samuel Alonso      | (NA) | (NA) | (NA) | (NA) | (NA) | (NA) | (NA) | (NA) | (NA) | (NA) |
+--------+--------------------+------+------+------+------+------+------+------+------+------+------+
"""
from MySQL import *

def mostrar():
    print("Este es el listado de clases:")
    consultaTotal(conexionDB(), "SELECT * FROM cursos;",True)

    # Obtención Curso
    while True:
        try:
            curso = int(input("Introduce el id del curso del alumno(valor entero entre 1 y 6):"))
            if curso < 1 or curso > 6:
                print("El id debe tener un valor entero entre el 1 y el 6")
            else:
                break
        except ValueError:
            print("El id del curso debe ser un número entero, del 1 al 6")

    clase = consultaSingular(conexionDB(), f"SELECT Ciclo, numCurso FROM cursos WHERE ID = {curso}")
    modulos = consultaTotal(conexionDB(),f"SELECT * FROM modulos WHERE id_curso = {curso}",False)
    alumnos = consultaTotal(conexionDB(),f"SELECT * FROM alumnos WHERE Curso = {curso}",False)

    #Formateo de las cabeceras de la tabla
    print(f"{"+":-<9}{"+":-<21}", end="")
    for modulo in modulos:
        print(f"{"+":-<7}", end="")
    print("+")
    Clase = clase[1]+ " " + clase[0]
    print(f"|{Clase:^8}| {"Alumno":<19}|", end="")
    for modulo in modulos:
        print(f"{modulo[2]:^6}|",end="")
    print("")
    print(f"{"+":-<9}{"+":-<21}", end="")
    for modulo in modulos:
        print(f"{"+":-<7}", end="")
    print("+")

    #Muestreo de los resultados obtenidos de la consulta con formato
    for alumno in alumnos:
        notas = consultaTotal(conexionDB(), f"SELECT * FROM notas WHERE ID_Alumno = {alumno[0]} and id_curso = {curso}", False)
        nombre = alumno[1] + " " + alumno[2]
        print(f"| {alumno[0]:0>6} | {nombre:<18.18} |",end="")
        for nota in notas:
            if nota[2] == 0:
                print(f"{"(NA)":^6}|",end="")
            else:
                print(f"{nota[2]:^6}|", end="")
        print("")
    print(f"{"+":-<9}{"+":-<21}", end="")
    for modulo in modulos:
        print(f"{"+":-<7}", end="")
    print("+")