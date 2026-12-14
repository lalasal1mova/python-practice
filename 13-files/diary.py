from datetime import datetime


while True:
    menu = int(input("1. Yeni qeyd\n2. Bütün qeydləri göstər\n3. Sözə görə axtar\n4. Çıxış\nEnter your operation: "))
    
    if menu == 1:
        file_name = input("Enter your file name: ")
        diary = str(input("Write your day in diary: "))
    
        now = datetime.now()
        formatted_date = now.strftime("[%d.%m.%Y %H:%M]")

        with open(file_name, "a", encoding = "utf-8") as f:
            f.write(formatted_date + " " + diary + "\n")

    elif menu == 2:
        file_name = input("Enter your file name: ")
        try:
            with open(file_name,"r", encoding = "utf-8") as f:
                notes = f.read()
                print(notes)

        except FileNotFoundError:
            print("Hele qeyd yoxdur")

    elif menu == 3:
        file_name = input("Enter your file name: ")
        word = str(input("Search by keyword: "))

        try:
            with open(file_name, encoding = "utf-8") as f:
                found = False
                for i in f:
                    if word.lower() in i.lower():
                        print(i)
                        found = True

                if not found:
                    print("Hec bir qeyd tapilmadi!")

        except FileNotFoundError:
            print("Fayl hele yaradilmayib!")

    elif menu == 4:
        print("Proqramdan cixilir...")
        break

    else:
        print("Yanlis secim!")
 