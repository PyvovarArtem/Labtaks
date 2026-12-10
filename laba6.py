def reverse_words(sentence: str) -> str:
    words = sentence.split()
    return " ".join(reversed(words))


# Приклад використання:
text = input("Введіть речення: ")
result = reverse_words(text)
print(result)