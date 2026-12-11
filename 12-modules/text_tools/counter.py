def count_words(text):
    words = text.split()
    count = len(words)

    return count

def count_vowels(text):
    vowels = "aıoueəiöü"
    count = 0

    for char in text.lower():
        for char in vowels:
            count += 1

    return count