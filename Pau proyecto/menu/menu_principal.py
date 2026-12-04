from clases.almacen import guardar_datos
from diseno.pantallas import mostrar_menu_principal, mostrar_despedida
from menu.gestion import administrar
from menu.control_asistencia import tomar_asistencia, consultar_reportes
from menu.entrada import pausar


def menu_principal():
    while True:
        mostrar_menu_principal()

        opcion = input("Elija una opcion: ").strip()

        if opcion == "1":
            administrar("profesores")
        elif opcion == "2":
            administrar("materias")
        elif opcion == "3":
            administrar("estudiantes")
        elif opcion == "4":
            tomar_asistencia()
            pausar()
        elif opcion == "5":
            consultar_reportes()
            pausar()
        elif opcion == "6":
            guardar_datos()
            pausar()
        elif opcion == "7":
            guardar_datos()
            mostrar_despedida()
            break
        else:
            print("Opcion no valida, intente de nuevo.")
            pausar()