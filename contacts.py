contacts = {"Aysel": "050-111-22-33", "Murad": "055-444-55-66", "Leyla": "070-777-88-99"}

while True:
    try:
        name = str(input("Enter your name: "))

        if name.lower() == "stop":
            break

        for key, value in contacts.items():
            if key.lower() == name.lower():
                print(value)
                break

        else:
            raise KeyError

    except KeyError:
        print("Bu ad kitabcada yoxdur")
