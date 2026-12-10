def factorial(n):
    fact = 1

    for i in range(n):
        fact *= i+1

    return fact

try:
    n = int(input("Enter a number: "))

    if not isinstance(n, int):
        raise TypeError

    if n < 0:
        raise ValueError

    print(factorial(n))

except TypeError:
    print("Yalniz tam eded qebul edir")

except ValueError:
    print("Menfi ededin faktorialin yoxdur")