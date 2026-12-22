import mysql.connector
from mysql.connector import Error

try:
    conexion = mysql.connector.connect(host="localhost",
                                       port=3306,
                                       user="userDAM2",
                                       password="RealOviedo",
                                       database="instituto")
    if conexion.is_connected():
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM notas;")
        filas = cursor.fetchall()
        print(filas)
        for fila in filas:
            print(fila)
except Error as e:
    print(f"Error al conectar a MYSQL: {e} ")
finally:
    if "cursor" in locals() and cursor:
        cursor.close()
    if "conexion" in locals() and conexion.is_connected():
        conexion.close()