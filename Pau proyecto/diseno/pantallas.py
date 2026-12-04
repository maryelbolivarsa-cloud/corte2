def linea():
    print("==============================================")


def titulo(texto):
    print("===== " + texto + " =====")


def subtitulo(texto):
    print("--- " + texto + " ---")


def mostrar_menu_principal():
    print()
    linea()
    print("   SISTEMA UNIVERSITARIO DE REGISTRO Y ASISTENCIA")
    linea()
    print("1. Gestion de profesores")
    print("2. Gestion de materias")
    print("3. Gestion de estudiantes")
    print("4. Registrar asistencia")
    print("5. Consultar reportes")
    print("6. Guardar datos")
    print("7. Salir")


def mostrar_menu_gestion(nombre):
    titulo("GESTION DE " + nombre)
    print("1. Registrar nuevo")
    print("2. Ver listado")
    print("3. Editar")
    print("4. Eliminar")
    print("5. Volver al menu principal")


def mostrar_despedida():
    print("¡Gracias por usar el sistema. Hasta luego!")