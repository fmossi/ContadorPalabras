import random

"""Juego de ahorcado en consola.

El jugador intenta adivinar una palabra letra por letra antes de
alcanzar el máximo de errores permitidos.
"""

WORDS = [
    "python",
    "programacion",
    "teclado",
    "pantalla",
    "variable",
    "funcion",
    "algoritmo",
    "internet",
]
MAX_ERRORS = 6


def draw_hangman(errors: int) -> str:
    """Devuelve el dibujo ASCII del ahorcado según la cantidad de errores."""
    stages = [
        """
 +---+
 |   |
     |
     |
     |
     |
=======
""",
        """
 +---+
 |   |
 O   |
     |
     |
     |
=======
""",
        """
 +---+
 |   |
 O   |
 |   |
     |
     |
=======
""",
        """
 +---+
 |   |
 O   |
/|   |
     |
     |
=======
""",
        """
 +---+
 |   |
 O   |
/|\\  |
     |
     |
=======
""",
        """
 +---+
 |   |
 O   |
/|\\  |
/    |
     |
=======
""",
        """
 +---+
 |   |
 O   |
/|\\  |
/ \\  |
     |
=======
""",
    ]
    return stages[errors]


def choose_word() -> str:
    """Selecciona una palabra aleatoria de WORDS y la devuelve en mayúsculas."""
    return random.choice(WORDS).upper()


def show_progress(word: str, guessed_letters: set[str]) -> str:
    """Muestra letras adivinadas y guiones bajos para las pendientes."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def ask_letter(used_letters: set[str]) -> str | None:
    """Pide una letra válida al usuario o None si escribe SALIR."""
    while True:
        entry = input("Ingresa una letra (o escribe SALIR): ").strip().upper()

        if entry == "SALIR":
            return None

        if len(entry) != 1 or not entry.isalpha():
            print("Entrada invalida. Escribe solo una letra.")
            continue

        if entry in used_letters:
            print("Esa letra ya fue usada. Prueba otra.")
            continue

        return entry


def play() -> None:
    """Ejecuta el ciclo principal del juego hasta ganar, perder o salir."""
    secret_word = choose_word()
    guessed_letters: set[str] = set()
    used_letters: set[str] = set()
    errors = 0

    print("Juego del Ahorcado")
    print("Adivina la palabra letra por letra.")

    while errors < MAX_ERRORS:
        progress = show_progress(secret_word, guessed_letters)

        print(draw_hangman(errors))
        print(f"Palabra: {progress}")
        print(f"Letras usadas: {' '.join(sorted(used_letters)) if used_letters else '-'}")
        print(f"Intentos restantes: {MAX_ERRORS - errors}")

        if "_" not in progress:
            print("Ganaste! Adivinaste la palabra.")
            return

        letter = ask_letter(used_letters)
        if letter is None:
            print("Juego finalizado por el usuario.")
            return

        used_letters.add(letter)

        if letter in secret_word:
            guessed_letters.add(letter)
            print("Bien! Esa letra esta en la palabra.")
        else:
            errors += 1
            print("No esta esa letra. Pierdes un intento.")

    print(draw_hangman(errors))
    print(f"Perdiste. La palabra era: {secret_word}")


if __name__ == "__main__":
    play()
