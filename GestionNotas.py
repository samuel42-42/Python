import DatosAux

# Dato Global con la Lista de Notas:
ListaNotas = []

# Inicialización de las Tuplas constantes:
print("Módulos:",len(DatosAux.Modulos))
print("Alumnos:",len(DatosAux.Alumnos))

# Creación inicial de la Lista de Notas para el Alumno de ID="00"
for i in range(len(DatosAux.Modulos)):
    datoNota = {"ID":"00", "Modulo":DatosAux.Modulos[i], "Nota":7.50}
    ListaNotas.append(datoNota)
print("Notas:",len(ListaNotas))
