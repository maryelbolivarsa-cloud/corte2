from clases.almacen import estudiantes, materias, asistencias, guardar_datos
from diseno.pantallas import titulo
from diseno.reportes import mostrar_reporte
from menu.entrada import pedir_dato


def tomar_asistencia():
    titulo("TOMAR ASISTENCIA")
    codigo = pedir_dato("Codigo del estudiante: ")
    if codigo not in estudiantes:
        print("Ese estudiante no esta registrado.")
        return

    estudiante = estudiantes[codigo]
    print("Estudiante:", estudiante.nombre)
    if estudiante.materia in materias:
        print("Materia:", materias[estudiante.materia].nombre)

    fecha = pedir_dato("Fecha de la clase (DD/MM/AAAA): ")
    print("A = Asistio")
    print("F = Falto")
    estado = input("Estado: ").strip().upper()

    if asistencias[codigo].registrar(fecha, estado):
        guardar_datos()


def consultar_reportes():
    titulo("CONSULTAR REPORTES")
    codigo = pedir_dato("Codigo del estudiante: ")
    if codigo not in estudiantes:
        print("Ese estudiante no esta registrado.")
        return

    estudiante = estudiantes[codigo]
    print("\nEstudiante:", estudiante.nombre)
    print("Carrera:", estudiante.carrera)
    if estudiante.materia in materias:
        print("Materia:", materias[estudiante.materia].nombre)

    mostrar_reporte(asistencias[codigo])