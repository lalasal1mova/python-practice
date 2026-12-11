from text_tools.counter import count_words, count_vowels 
from text_tools.clenaer import remove_punctuation, capitalize_words

text = str(input("Enter a text: "))

print(f"A count of the words: {count_words(text)}")
print(f"A count of the vowels: {count_vowels(text)}")
print(f"A text with punctutaion removed: {remove_punctuation(text)}")
print(f"A text with capitalize words: {capitalize_words(text)}")