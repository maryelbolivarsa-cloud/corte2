from clases.almacen import profesores, materias, estudiantes, asistencias, guardar_datos
from clases import Profesor, Materia, Estudiante, Asistencia
from diseno.pantallas import subtitulo, mostrar_menu_gestion
from menu.entrada import pedir_dato, pausar


def registrar(tipo, registros):
    subtitulo("Registrar nuevo")
    codigo = pedir_dato("Codigo: ")
    if codigo in registros:
        print("Ya existe un registro con ese codigo.")
        return

    nombre = pedir_dato("Nombre: ")

    if tipo == "profesores":
        area = pedir_dato("Area de especialidad: ")
        profesores[codigo] = Profesor(codigo, nombre, area)

    elif tipo == "materias":
        codigo_profesor = pedir_dato("Codigo del profesor: ")
        if codigo_profesor not in profesores:
            print("Ese profesor no esta registrado.")
            return
        materias[codigo] = Materia(codigo, nombre, codigo_profesor)

    else:
        carrera = pedir_dato("Carrera: ")
        codigo_materia = pedir_dato("Codigo de la materia: ")
        if codigo_materia not in materias:
            print("Esa materia no esta registrada.")
            return
        estudiantes[codigo] = Estudiante(codigo, nombre, carrera, codigo_materia)
        asistencias[codigo] = Asistencia(codigo)

    guardar_datos()
    print("Registro creado.")


def listar(tipo, registros, titulo):
    subtitulo("Listado de " + titulo)
    if len(registros) == 0:
        print("Todavia no hay registros.")
        return

    for codigo in registros:
        r = registros[codigo]
        r.mostrar()
        if tipo == "materias" and r.profesor in profesores:
            print("Nombre del profesor:", profesores[r.profesor].nombre)
        elif tipo == "estudiantes" and r.materia in materias:
            print("Nombre de la materia:", materias[r.materia].nombre)


def editar(tipo, registros):
    subtitulo("Editar registro")
    codigo = pedir_dato("Codigo del registro a editar: ")
    if codigo not in registros:
        print("No se encontro ese codigo.")
        return

    nombre = pedir_dato("Nuevo nombre: ")

    if tipo == "profesores":
        area = pedir_dato("Nueva area: ")
        registros[codigo].nombre = nombre
        registros[codigo].area = area

    elif tipo == "materias":
        codigo_profesor = pedir_dato("Nuevo codigo del profesor: ")
        if codigo_profesor not in profesores:
            print("Ese profesor no esta registrado.")
            return
        registros[codigo].nombre = nombre
        registros[codigo].profesor = codigo_profesor

    else:
        carrera = pedir_dato("Nueva carrera: ")
        codigo_materia = pedir_dato("Nuevo codigo de materia: ")
        if codigo_materia not in materias:
            print("Esa materia no esta registrada.")
            return
        registros[codigo].nombre = nombre
        registros[codigo].carrera = carrera
        registros[codigo].materia = codigo_materia

    guardar_datos()
    print("Registro actualizado.")


def eliminar(tipo, registros):
    subtitulo("Eliminar registro")
    codigo = pedir_dato("Codigo del registro a eliminar: ")
    if codigo not in registros:
        print("No se encontro ese codigo.")
        return

    # No se puede borrar algo que otros registros estan usando
    en_uso = False
    if tipo == "profesores":
        for cod in materias:
            if materias[cod].profesor == codigo:
                en_uso = True
    elif tipo == "materias":
        for cod in estudiantes:
            if estudiantes[cod].materia == codigo:
                en_uso = True

    if en_uso == True:
        print("No se puede eliminar porque hay otros registros que dependen de este.")
        return

    confirmar = input("Esta seguro de que desea eliminarlo? (S/N): ").strip().upper()
    if confirmar != "S":
        print("Eliminacion cancelada.")
        return

    del registros[codigo]
    if tipo == "estudiantes" and codigo in asistencias:
        del asistencias[codigo]

    guardar_datos()
    print("Registro eliminado.")


def administrar(tipo):
    if tipo == "profesores":
        registros = profesores
        titulo = "PROFESORES"
    elif tipo == "materias":
        registros = materias
        titulo = "MATERIAS"
    else:
        registros = estudiantes
        titulo = "ESTUDIANTES"

    while True:
        mostrar_menu_gestion(titulo)

        opcion = input("Elija una opcion: ").strip()

        if opcion == "1":
            registrar(tipo, registros)
        elif opcion == "2":
            listar(tipo, registros, titulo)
        elif opcion == "3":
            editar(tipo, registros)
        elif opcion == "4":
            eliminar(tipo, registros)
        elif opcion == "5":
            break
        else:
            print("Opcion no valida.")

        pausar()