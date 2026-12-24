"""
La clase MySQL es una clase auxiliar que realiza
las consultas, DML, y conexiones de MySQL.
"""

import mysql.connector
from mysql.connector.errors import Error


def conexionDB():
    """
    El método conexionDB abre la conexión con la DB.
    Las conexiones nunca se cierran desde este método.
    """
    try:
        conexion = mysql.connector.connect(host="localhost",
                                           port=3306,
                                           user="userDAM2",
                                           password="RealOviedo",
                                           database="instituto")
        return conexion
    except Error as problemaConexion:
        print(f"Error {problemaConexion.errno}: {problemaConexion.msg}")
        print(f"SQLState: {problemaConexion.sqlstate}")



def consultaSingular(conexion, consulta):
    """
    El método consultaSingular es para las consultas de un único resultado,
    es casi idéntico al método :meth:`MySQL.consultaTotal`, pero se hace para facilitar el entendimiento
    del programa en las clases que usen los métodos de consultas.

    :param conexion: Conexión con la base de datos
    :param consulta: El query SQL a ejecutar para realizar la consulta
    :return resultado: El resultado extraído de la consulta de valor único
    """
    global cursor
    try:
        if conexion.is_connected():
            cursor = conexion.cursor()
            cursor.execute(consulta)
            fila = cursor.fetchone()
            #Se indica que no se muestran resultados y no se devuelve la fila
            if fila is None:
                print("Sin resultados")
            else:
                return fila
    except Error as problemaConsulta:
        print(f"Error {problemaConsulta.errno}: {problemaConsulta.msg}")
        print(f"SQLState: {problemaConsulta.sqlstate}")
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexion" in locals() and conexion.is_connected():
            conexion.close()


def consultaTotal(conexion,consulta, mostrar):
    """
    El método consultaTotal es para las consultas de múltiples resultados,
    comparte muchas similitudes con el método :meth:`MySQL.consultaSingular`.

    :param conexion: Conexión con la base de datos
    :param consulta: El query SQL a ejecutar para realizar la consulta
    :return resultados: Los resultados extarídos de la consulta múltiple
    """
    global cursor
    try:
        if conexion.is_connected():
            resultados = False
            count = 0
            cursor = conexion.cursor()
            cursor.execute(consulta)
            filas = cursor.fetchall()
            if mostrar is True:
                for fila in filas:
                    print(fila)
                    count = count + 1
                    resultados = True
                if resultados is False:
                    print("Sin resultados.")
                else:
                    print(f"{count} resultados.")
            return filas
    except Error as problemaConsulta:
        print(f"Error {problemaConsulta.errno}: {problemaConsulta.msg}")
        print(f"SQLState: {problemaConsulta.sqlstate}")
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexion" in locals() and conexion.is_connected():
            conexion.close()



def DMLFila(conexion,sql, parametros, tipo):
    """
    El método DMLFila es un método que hace uso del DML de MySql
    para integrar, eliminar o modificar los datos deseados especificados en los parámetros obligatorios del método.
    Inicia una transacción para hacer el DML seguro, si sucede algún problema antes de hacer commit,
    se cancelará la transacción, se hará rollback y no se realizará ningún cambio en la BBDD.

    :param conexion: Conexión con la base de datos.
    :param sql: Sentencia DML.
    :param parametros: Parámetros que requiera la sentencia DML.
    :param tipo: Tipo de sentencia DML (INSERT, UPDATE, DELETE).
    :return exito: Devuelve si la sentencia DML se ha realizado con éxito en la BD.
    """
    global cursor
    try:
        if conexion.is_connected():
            conexion.start_transaction()
            cursor = conexion.cursor()
            fila = cursor.execute(sql,parametros)
            conexion.commit()

            if tipo == "INSERT":
                print(f"Se han añadido con éxito los datos")
            elif tipo == "UPDATE":
                print(f"Datos actualizados correctamente")
            elif tipo == "DELETE":
                print(f"Los datos se han eliminado correctamente")
            return True
    except Error as problemaAdicionFila:
        if tipo == "INSERT":
            print("Ha ocurrido un error al intentar realizar la inserción de datos, no se han añadido los datos a la base de datos.")
        elif tipo == "UPDATE":
            print("Ha ocurrido un error al intentar actualizar los datos, no se han hecho cambios en la base de datos.")
        elif tipo == "DELETE":
            print(f"Ha ocurrido un error al intentar borrar los datos, no se han borrado los datos de la base de datos.")
        print(f"Error {problemaAdicionFila.errno}: {problemaAdicionFila.msg}")
        print(f"SQLState: {problemaAdicionFila.sqlstate}")
        if conexion.in_transaction:
            conexion.rollback()
        return False
    finally:
        if "cursor" in locals():
            cursor.close()
        if "conexion" in locals() and conexion.is_connected():
            conexion.close()