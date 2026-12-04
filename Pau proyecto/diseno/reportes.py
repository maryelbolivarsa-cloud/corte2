from config import MAX_FALLA
def mostrar_reporte(asistencia):
    total = asistencia.total_clases()

    print(" REPORTE DE ASISTENCIA ")
    print("Clases registradas:", total)
    print("Asistencias:", asistencia.asistencias)
    print("Inasistencias:", asistencia.inasistencias)

    if total > 0:
        print("Porcentaje de asistencia:", round(asistencia.porcentajes(), 2), "%")
    else:
        print("Todavia no hay clases registradas para este estudiante.")

    print("Penalizacion de nota:")
    if asistencia.tiene_penalizacion():
        print("Tiene mas de", MAX_FALLA, "fallas, se le aplica una reduccion del 30% en la nota final.")
    else:
        print("Tiene", MAX_FALLA, "fallas o menos, no hay penalizacion.")

    print(" Historial:")
    if len(asistencia.detalles) == 0:
        print("  Sin registros de fechas.")
    else:
        for detalle in asistencia.detalles:
            print("  " + detalle)