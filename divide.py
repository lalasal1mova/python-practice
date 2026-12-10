try:  
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))

    result = n1 / n2

except ValueError:
    print("Yalniz reqem yazin")

except ZeroDivisionError:
    print("Sifira bolmek olmaz")

else:
    print(f"n1 / n2 = {result}")

finally:
    print("Hesablama bitdi")