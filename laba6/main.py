from laba6.decorator import reverse_words


@reverse_words
def read_text() -> str:
    return input("Введіть речення: ")


if __name__ == "__main__":
    reversed_sentence = read_text()
    print("Результат:", reversed_sentence)