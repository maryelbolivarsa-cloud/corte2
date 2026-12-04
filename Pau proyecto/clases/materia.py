from clases.registro import Registro
class Materia(Registro):
    def __init__(self,codigo,nombre,profesor):
        super().__init__(codigo,nombre)
        self.profesor = profesor

    def mostrar(self):
        print("Materia")
        super().mostrar()
        print("Codigo del profesor: ",self.profesor)    