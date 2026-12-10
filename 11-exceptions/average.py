l = []

reject = 0

while True:
    try:
        num = input("Enter a number: ")
        if num.lower() == 'stop':
            break
        
        num = float(num)

        if not num.is_integer() or (num < 0 or num > 100):
            raise ValueError
       
        else:
            l.append(num)

    except ValueError:
        reject += 1
        print("Bu bal qebul edilmedi")

try:
    sum = 0
    for i in l:
        sum += i

    if len(l) == 0:
        raise ZeroDivisionError

    average = sum / len(l)

    print(f"Qebul olunan ballar: {len(l)}")
    print(f"Redd edilen ballar: {reject}")
    print(f"Orta bal: {average}")

except ZeroDivisionError:
    print("Bal daxil edilmedi")