import string

with open("message.txt", "r", encoding="utf-8") as f:
    message = f.read()

with open("bad_words.txt", "r", encoding="utf-8") as f:
    bad = f.read().splitlines()

words = message.split()
result = []
count = 0

for word in words:
    clean_word = word.strip(string.punctuation)

    if clean_word.lower() in bad:
        censored = "*" * len(clean_word)

        result.append(word.replace(clean_word, censored))
        count += 1
    else:
        result.append(word)

with open("message_clean.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(result))

print("Evez olunan sozlerin sayi:", count)