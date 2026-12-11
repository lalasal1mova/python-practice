from tabulate import tabulate

students = [
    ("Aysel", 95, "A"),
    ("Murad", 72, "C"),
    ("Leyla", 84, "B")
]

headers = ["Name", "Score", "Grade"]

print(tabulate(students, headers=headers, tablefmt="grid"))