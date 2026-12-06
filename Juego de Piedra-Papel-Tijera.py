# JUEGO PIEDRA, PAPEL O TIJERA
# Este código sigue el diagrama de flujo hecho en Raptor, bloque por bloque.

# Inicio: el marcador de los dos usuarios empieza en 0
usuario1_puntos = 0
usuario2_puntos = 0

seguir = 1

# Bucle principal: cada vuelta es una ronda.
# Termina cuando el usuario responde 2 (No) en "¿Jugar otra ronda?"
while seguir != 2:

    # Mostrar las opciones
    print("1: Piedra, 2: Papel, 3: Tijera")

    # Opción del Usuario 1
    usuario1 = int(input("Ingrese la opción del Usuario 1 (1, 2, 3): "))

    # Validación del Usuario 1: se repite SOLO esta pregunta hasta que sea 1, 2 o 3
    while usuario1 < 1 or usuario1 > 3:
        print("Opción no válida. Intente nuevamente.")
        usuario1 = int(input("Ingrese la opción del Usuario 1 (1, 2, 3): "))

    # Opción del Usuario 2
    usuario2 = int(input("Ingrese la opción del Usuario 2 (1, 2, 3): "))

    # Validación del Usuario 2: se repite SOLO esta pregunta hasta que sea 1, 2 o 3
    while usuario2 < 1 or usuario2 > 3:
        print("Opción no válida. Intente nuevamente.")
        usuario2 = int(input("Ingrese la opción del Usuario 2 (1, 2, 3): "))

    # ¿Las opciones son iguales? -> empate
    if usuario1 == usuario2:

        print("Resultado: Empate")

    else:

        # ¿Gana el Usuario 1? (piedra vence a tijera, papel a piedra, tijera a papel)
        if (usuario1 == 1 and usuario2 == 3) or \
           (usuario1 == 2 and usuario2 == 1) or \
           (usuario1 == 3 and usuario2 == 2):

            usuario1_puntos += 1
            print("¡Ganó el Usuario 1!")

        else:

            # Si no hubo empate ni ganó el Usuario 1, gana el Usuario 2
            usuario2_puntos += 1
            print("¡Ganó el Usuario 2!")

    # Marcador de la ronda
    print("Marcador - Usuario 1:", usuario1_puntos)
    print("Marcador - Usuario 2:", usuario2_puntos)

    # ¿Jugar otra ronda? (1 = Sí, 2 = No)
    seguir = int(input("¿Jugar otra ronda? (1 = Sí, 2 = No): "))

# Fin del juego: marcador final
print("Marcador final - Usuario 1:", usuario1_puntos)
print("Marcador final - Usuario 2:", usuario2_puntos)