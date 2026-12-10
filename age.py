while True:
    try:
        age = int(input("Enter your age: "))

        if age < 0 or age > 120:
            print("Bele yas ola bilmez")
            continue

        print(f'Siz 2026-ci ilde {age} yasiniz var')
        break

    except ValueError:
        print("Zehmet olmasa reqem yazin")
    

    