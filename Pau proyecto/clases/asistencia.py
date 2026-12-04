from config import MAX_FALLA
class Asistencia:
    def __init__(self,codigo_estudiante):
        self.codigo_estudiante = codigo_estudiante
        self.asistencias = 0
        self.inasistencias = 0
        self.detalles = []

    def registrar(self,fecha,estado):
        if estado == "A":
            self.asistencias = self.asistencias + 1
            self.detalles.append(fecha + " -Asistio")
            print("Asistencia registrada con exito")
            return True
        elif estado == "F":
            self.inasistencias = self.inasistencias + 1
            self.detalles.append(fecha + " -Falto")
            print("Inasistencia registrada con exito")
            return True    

        else:
            print("Estado no valido por favor escriba A(asistio) o F(falto).")
            return False

    def total_clases(self):
        return self.asistencias + self.inasistencias

    def porcentajes(self):
        total= self.total_clases()
        if total == 0:
           return 0.0
        return float(self.asistencias) / total*100
    def tiene_penalizacion(self):
        if self.inasistencias > MAX_FALLA:
           return True 
        else:
            return False