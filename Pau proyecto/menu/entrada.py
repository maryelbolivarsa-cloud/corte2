def pedir_dato(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato !="":
            break
        print("Este campo no puede quedar vacio.")    
    return dato
def pausar():
    input("Presione enter para contunuar...")
        