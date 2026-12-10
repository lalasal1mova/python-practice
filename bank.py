def withdraw(balance, amount):
    result = balance - amount
    return result

balance = 500
attemp = 3

while attemp != 0:
    try:
        amount = int(input("Enter your withdraw amount: "))

        if amount <= 0:
            raise ValueError("Mebleg musbet olmalidir")

        elif amount > balance:
            raise ValueError("Balansda kifayet qeder pul yoxdur")

        balance = withdraw(balance, amount)
        print(f"Balansiniz: {balance}")
        attemp -= 1

    except ValueError as e:
        print(e)

    
