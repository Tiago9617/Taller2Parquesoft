import random

opciones = ["piedra", "papel", "tijera"]
gana_a = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}

print("=== Piedra, Papel o Tijera ===")
print("Escribe 'salir' para terminar.\n")

while True:
    jugador = input("Elige piedra, papel, tijera o Salir para terminar el juego: ").strip().lower()

    if jugador == "salir":
        print("¡Gracias por jugar!")
        break

    if jugador not in opciones:
        print("Opción no válida. Intenta de nuevo.\n")
        continue

    computadora = random.choice(opciones)
    print(f"La computadora eligió: {computadora}")

    if jugador == computadora:
        print("¡Empate!\n")
    elif gana_a[jugador] == computadora:
        print("¡Ganaste!\n")
    else:
        print("Perdiste.\n")
