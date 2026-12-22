from Repaso import DatosAux

#Función para pedir el Alumno, devuelve su ID
def pedirAlumno():
    while True:
        nombre = input("Introduce el nombre del alumno:")
        for i in range(len(DatosAux.Alumnos)):
            if nombre in DatosAux.Alumnos[i]["Nombre"]:
                return DatosAux.Alumnos[i]["ID"]

        print("El alumno seleccionado no existe")


#Función para pedir el módulo, devuelve su nombre
def pedirModulo():
    while True:
        modulo = input("Introduce el nombre del módulo:")
        for i in range(len(DatosAux.Alumnos)):
            if modulo in DatosAux.Modulos:
                return modulo

        print("El módulo seleccionado no existe")

#Función de inserción de notas, pide el nombre del alumno y módulo antes de pedir la nota.
#Después, devuelve el valor para que lo maneje la clase GestionNotas
def insertar():
    notaAlumno = {"ID": pedirAlumno(), "Módulo": pedirModulo(), "Nota": ""}
    while True:
        nota = float (input("Introduce la nota:"))
        if nota <=10.0 or nota >= 0.0:
            notaAlumno["Nota"] = str(nota)
            print(notaAlumno)
            break
    return notaAlumno


#Función de borrado de notas, pide el nombre del alumno y el módulo.
#Luego, los devuelve como valores para que lo maneje la clase GestionNotas
def borrar():
    return pedirAlumno(), pedirAlumno()



#Función de muestreo de Alumnos.
#Busca el alumno en DatosAux.Alumnos y luego lo devuelve para que GestioNotas lo maneje
def mostrarAlumno():
    while True:
        nombre = input("Introduce el nombre del alumno:")
        for i in range (len(DatosAux.Alumnos)):
            if nombre in DatosAux.Alumnos[i]["Nombre"]:
                alumno = DatosAux.Alumnos[i]
                return alumno