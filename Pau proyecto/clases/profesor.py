from clases.registro import Registro

class Profesor(Registro):
    def __init__(self,codigo,nombre,area):
        super().__init__(codigo,nombre)
        self.area = area
    def mostrar(self):
        print("Nombre del Profesor")
        super().mostrar()
        print("Area del profesor: ",self.area)    