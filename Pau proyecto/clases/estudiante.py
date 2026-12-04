from clases.registro import Registro

class Estudiante(Registro):
    def __init__(self, codigo, nombre, carrera, materia):
        super().__init__(codigo, nombre)
        self.carrera = carrera
        self.materia = materia  
    def mostrar(self):
        print("Estudiante")
        super().mostrar()
        print("Carrera:", self.carrera)
        print("Codigo de la materia:", self.materia)