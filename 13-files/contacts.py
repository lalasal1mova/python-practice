import json

def create_backup(contacts):
    with open("contacts_backup.json", "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)

while True:
    menu = int(input("1.kontaktları göstər\n2.Elavə et\n3.sil\n4.axtar\n5.çıxış\nEnter your operation: "))

    try:
        with open("contacts.json", "r", encoding="utf-8") as f:
            contacts = json.load(f)

    except FileNotFoundError:
        print("Fayl tapilmadi!")
        contacts = {}

    except json.JSONDecodeError:
        print("Fayl korlanıb, boş siyahı ilə başlanır")
        contacts = {}

    if menu == 1:
        if contacts:
            for name, number in contacts.items():
                print(f"{name}: {number}")
        else:
            print("Kontakt siyahısı boşdur!")

    elif menu == 2:
        create_backup(contacts)

        name = input("Enter contact name: ")
        number = input("Enter contact number: ")

        contacts[name] = number

        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)

        print("Contact added!")

    elif menu == 3:
        rm_contact = str(input("Enter the contact name that you want to delete: "))
        if rm_contact in contacts:
            create_backup(contacts)

            del contacts[rm_contact]

            with open("contacts.json", "w", encoding="utf-8") as f:
                json.dump(contacts, f, ensure_ascii=False, indent=2)

            print("Contact deleted!")

        else:
            print("Contact not found!")

    elif menu == 4:
        find_cont = input("Enter contact name to search: ")

        if find_cont in contacts:
            print(f"{find_cont}: {contacts[find_cont]}")
        else:
            print("Contact not found!")

    elif menu == 5:
        break

    else:
        print("Wrong operation number")