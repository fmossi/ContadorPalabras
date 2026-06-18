def count_words(text: str) -> int:
    # split() sin argumentos separa por espacios en blanco y evita contar espacios extra.
    words = text.split()
    return len(words)


def count_characters(text: str, include_spaces: bool = True) -> int:
    if include_spaces:
        return len(text)
    return len("".join(text.split()))


def main() -> None:
    print("Contador de palabras")
    print("Ingresa una frase de hasta 4 palabras.")

    while True:
        phrase = input("Escribe una frase: ").strip()

        if not phrase:
            print("No ingresaste texto.")
            continue

        total_words = count_words(phrase)
        if total_words > 4:
            print("La frase es demasiado larga. Debe tener como maximo 4 palabras.")
            continue

        break

    total_chars_with_spaces = count_characters(phrase, include_spaces=True)
    total_chars_without_spaces = count_characters(phrase, include_spaces=False)

    print(f"La frase tiene {total_words} palabra(s).")
    print(f"Caracteres (con espacios): {total_chars_with_spaces}")
    print(f"Caracteres (sin espacios): {total_chars_without_spaces}")


if __name__ == "__main__":
    main()
