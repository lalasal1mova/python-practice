import json, csv

while True:
    menu = int(input("1.Mehsul elave et\n2.Siyahini goster\n3.Alindi kimi isare et\n4.Ixrac et\n5.Cixis\nEnter your operation: "))

    with open("shopping.json", encoding="utf-8") as f:
        data = json.load(f)

    if menu == 1:
        try:
            mehsul = input("Enter product name: ")
            miqdar = int(input("Enter count of the product: "))
            qiymet = float(input("Enter price of the product: "))
            alinib = False

            product = {
                "ad": mehsul,
                "miqdar": miqdar,
                "qiymət": qiymet,
                "alınıb": alinib
            }

            data.append(product)

            with open("shopping.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

            print("Mehsul elave edildi!")

        except ValueError:
            print("Miqdar ve qiymet reqem olmalidir!")

    elif menu == 2:
        if data:
            for dict in data:
                print("--------------")
                for key, value in dict.items():
                    if value == True and key == "alınıb":
                        value = "✓"
                    print(f"{key}: {value}")
        else:
            print("Siyahı boşdur!")

    elif menu == 3:
        name = str(input("Enter product name that you want to marked as purchased: "))

        for dict in data:
            if dict["ad"] == name:
                dict["alınıb"] = True
                print(f"{name} mehsulu alindi olaraq qeyd edildi!")
                break

        else:
            print("Mehsul tapilmadi!")

        with open("shopping.json", "w", encoding = "utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    elif menu == 4:
        if data:
            with open("shopping_export.csv", "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())

                writer.writeheader()
                writer.writerows(data)

            print("Melumatlar CSV faylina ixrac edildi!")
            
        else:
            print("Siyahi bosdur!")

    elif menu == 5:
        print("Proqram bitdi!")
        break