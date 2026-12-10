fruits = ["alma", "armud", "banan", "gilas", "nar"]

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Nomre reqem olmalidir")

try:
    for i in range(len(fruits)):
        if num == i or num == -(i+1):
            print(fruits[num])
            break
    else:
        raise IndexError

except IndexError:
    print("Siyahida bele nomre movcud deyil")