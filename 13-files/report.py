import csv

with open("report.csv", encoding="utf-8-sig", newline="") as f:
    data = list(csv.DictReader(f))

sorted_data = sorted(data, key = lambda x: float(x["orta_bal"]))


with open("report.csv", "w", encoding="utf-8-sig", newline="") as f:
    fieldnames = ["ad", "orta_bal", "qiymət", "status"]

    writer = csv.DictWriter(f, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(sorted_data)