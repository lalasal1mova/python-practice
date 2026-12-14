
import string
import os

row_count = 0
word_count = 0
with_space = 0
without_space = 0
longest_word = ""
most_repeated = ""

while True:
    file_name = input("Enter a file name: ")

    if not os.path.exists(file_name):
        answer = input("File does not exist. Do you want to create it? (yes/no): ")

        if answer.lower() == "yes":
            with open(file_name, "w", encoding="utf-8") as f:
                pass

            print("File created successfully!")

        else:
            print("Try again!")
            continue

    try:
        row_count = 0
        with_space = 0
        without_space = 0
        word_count = 0
        longest_word = ""
        most_repeated = ""

        with open(file_name, encoding="utf-8") as f:
            for line in f:
                row_count += 1

        with open(file_name, encoding="utf-8") as f:
            file = f.read()
            words = file.split()
            word_count = len(words)
            result = []

            for word in words:
                clean_word = ""

                for char in word:
                    if char not in string.punctuation:
                        clean_word += char

                if clean_word:
                    result.append(clean_word)

            if result:
                longest = result[0]

                for value in result:
                    if len(value) > len(longest):
                        longest = value

                longest_word = longest

            most_count = 0

            for word in result:
                count = result.count(word)

                if count > most_count:
                    most_count = count
                    most_repeated = word

        with open(file_name, encoding="utf-8") as f:
            for line in f:
                for char in line:
                    with_space += 1

                    if char != " ":
                        without_space += 1

        break

    except FileNotFoundError:
        print("Belə fayl yoxdur! Yenidən cəhd edin.")

print(f"Setir sayi: {row_count}")
print(f"Soz sayi: {word_count}")
print(f"Bosluqla simvol sayi: {with_space}")
print(f"Bosluqsuz simvol sayi: {without_space}")
print(f"En uzun soz: {longest_word}")
print(f"En cox tekrarlanan soz: {most_repeated}")
