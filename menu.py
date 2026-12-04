def seleccionar_nivel():
    print("BIENVENIDO AL JUEGO DE CONCENTRESE (MEMORIA)")
    print("1. Fácil (4x4 -8 parejas)")
    print("2. Intermedio (6x6 -18 parejas)")
    print("3. Difícil (8x8 -32 parejas)")
    print("Buena suerte :)")

    opcion = input("Selecciona un nivel (1-3): ")

    if opcion == "2":
        return 6, 6, "Intermedio"
    elif opcion == "3":
        return 8, 8, "Difícil"
    else:
        return 4, 4, "Fácil"

#Bloque de prueba aislaa
if __name__ == "__main__":
    f, c, nom = seleccionar_nivel()
    print(f"Prueba exitosa -> Nivel: {nom}, Matriz: {f}*{c}")