import json
import os
from config import ARCHIVO_DATOS
from clases import Profesor, Materia, Estudiante, Asistencia

profesores={}
materias={}
estudiantes={}
asistencias={}

def guardar_datos():
    datos = {
        "profesores":{},
        "materias":{},
        "estudiantes":{},
        "asistencias":{},
    }
    for codigo in profesores:
        p = profesores[codigo]
        datos["profesores"][codigo] = {"nombre": p.nombre, "area": p.area}

    for codigo in materias:
        m = materias[codigo]
        datos["materias"][codigo] = {"nombre": m.nombre, "profesor": m.profesor}

    for codigo in estudiantes:
        e = estudiantes[codigo]
        datos["estudiantes"][codigo] = {"nombre": e.nombre, "carrera": e.carrera, "materia": e.materia}

    for codigo in asistencias:
        a = asistencias[codigo]
        datos["asistencias"][codigo] = {
            "asistencias": a.asistencias,
            "inasistencias": a.inasistencias,
            "detalles": a.detalles
        }
    archivo = open(ARCHIVO_DATOS, "w", encoding="utf-8")
    json.dump(datos, archivo, indent=4, ensure_ascii=False)
    archivo.close()
    print("Datos guardados.")

def cargar_datos():
    if not os.path.exists(ARCHIVO_DATOS):
        print("No hay datos guardados, se empieza desde cero.")
        return

    archivo = open(ARCHIVO_DATOS, "r", encoding="utf-8")
    datos = json.load(archivo)
    archivo.close()
    for codigo in datos["profesores"]:
        p = datos["profesores"][codigo]
        profesores[codigo] = Profesor(codigo, p["nombre"], p["area"])

    for codigo in datos["materias"]:
        m = datos["materias"][codigo]
        if m["profesor"] in profesores:
            materias[codigo] = Materia(codigo, m["nombre"], m["profesor"])

    for codigo in datos["estudiantes"]:
        e = datos["estudiantes"][codigo]
        if e["materia"] in materias:
            estudiantes[codigo] = Estudiante(codigo, e["nombre"], e["carrera"], e["materia"])

    for codigo in datos["asistencias"]:
        a = datos["asistencias"][codigo]
        if codigo in estudiantes:
            registro = Asistencia(codigo)
            registro.asistencias = a["asistencias"]
            registro.inasistencias = a["inasistencias"]
            registro.detalles = a["detalles"]
            asistencias[codigo] = registro
    for codigo in estudiantes:
        if codigo not in asistencias:
            asistencias[codigo] = Asistencia(codigo)
    print("Datos anteriores cargados")     
             