from Repaso import NotasFunc
from DatosAux import Alumnos, Modulos
ListaNotas = []
continua = True

#Menú: se repetirá mientras continua == True
while continua:
    print("Menú:")
    print("1.Añadir nota a un alumno")
    print("2.Borrar nota de un alummno")
    print("3.Mostrar notas de un alumno")
    print("4.Mostrar todas las notas de clase")
    print("5.Salir")
    opcion = input("Introduce la opción:")
    match opcion:

        #Opción 1: Busca si existe o no la nota en el alumno, lo modifica en vez de añadir uno nuevo.
        #En caso contrario lo añade a la lista de notas
        case "1":
            existe = False
            #Pedirá los datos para insertar la nota
            nota = NotasFunc.insertar()
            #Buscará primero si la nota ya existe para ese alumno
            #Afirmativo: Modificará el valor. Negativo: Añadirá el valor a la lista
            for i in range (len(ListaNotas)):
                if ListaNotas[i]["Módulo"] == nota["Módulo"] and ListaNotas[i]["ID"] == nota["ID"]:
                    ListaNotas[i] = nota
                    existe = True
                    break
            if existe == False:
                ListaNotas.append(nota)


        #Opción 2: Busca la nota mediante el ID y módulo que le proporciona la función borrar.
        #Luego, muestra la nota y pide confirmación para borrarla.
        case "2":
            if (len(ListaNotas)) == 0:
                print ("La lista está vacía")
            else:
                Id, modulo = NotasFunc.borrar()
                for i in range (len(ListaNotas)):
                    if Id in ListaNotas[i]["ID"]:
                        if modulo in ListaNotas[i]["Módulo"]:
                            print(ListaNotas[i])
                            respuesta = input("¿Seguro que quieres eliminar la nota?(y/n):").lower()
                            if respuesta == "y":
                                print("Nota borrada")
                                ListaNotas.remove(ListaNotas[i])
                            else:
                                print("No se ha borrado la nota")
                                break


        #Opción 3: Con la función mostrarAlumno, busca las notas existentes para ese alumno.
        #Tiene un formato de tabla integrado
        case "3":
            if (len(ListaNotas)) == 0:
                print ("La lista está vacía")
            else:
                #Pedirá el nombre del alumno y obtendrá
                alumno = NotasFunc.mostrarAlumno()
                #Cabecera
                print(f"Nombre{"":4} - Módulo{"":2} - Nota")
                #Buscará todas las notas que el alumno tenga y las mostrará
                for i in range (len(ListaNotas)):
                    if ListaNotas[i]["ID"] == alumno["ID"]:
                        print(f"{(alumno["Nombre"]):10} | {ListaNotas[i]["Módulo"]:8} | {ListaNotas[i]["Nota"]:5}")


        #Opción 4: Cogerá un alumno a la vez y mirará si tiene valores dentro de ListaNotas, en ese caso,
        #Mostrará los valores de las notas, si no existe lo pondrá como *
        case "4":
            if (len(ListaNotas)) == 0:
                print ("La lista está vacía")
            else:
                #Cabeceras
                print(f"ID - Nombre{"":4}", end="")
                for modulo in Modulos:
                    print(f"- {modulo:^6}", end="")

                #Bucle para mirar las notas por alumno
                for alumno in Alumnos:
                    print("")
                    Id = alumno["ID"]
                    nombre = alumno["Nombre"]
                    aparece = False
                    for nota in ListaNotas:
                        #Si la nota no es suya, pasará al siguiente
                        if nota["ID"] == Id:
                            #Si no tiene notas en la lista, nunca llegará hasta aquí.
                            #Si tiene notas en la lista, se mostrará el alumno.
                            if aparece == False:
                                print(f"{Id} | {nombre:10}", end="")
                                aparece = True
                            #Buscará en cada módulo para ver si existe una nota del módulo
                            #Afirmativo: Pone la nota. Negativo: Pone "*".
                            for modulo in Modulos:
                                if modulo == nota["Módulo"]:
                                    print(f"| {nota["Nota"]:^6}", end="")
                                else:
                                    print(f"| {"*":^6}", end="")

        #Opción 5: Detendrá la ejecución
        case "5":
            print("Saliendo...")
            continua = False

        case _:
            print("La opción no existe, prueba de nuevo")