import string

def remove_punctuation(text):
    for char in string.punctuation:
        text = text.replace(char, "")

    return text

def capitalize_words(text): 
    words = text.split()
    result = " "

    for i in words:
        result += string.capwords(i) + " "

    return result
