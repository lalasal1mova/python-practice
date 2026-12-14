
import csv

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


with open("student.csv", encoding="utf-8", newline="") as f:
    student = csv.DictReader(f)

    max_scores = {
        "riyaziyyat": [0, ""],
        "fizika": [0, ""],
        "informatika": [0, ""]
    }

    group_average = {}
    group_count = {}

    for line, row in enumerate(student, start=2):
        try:
            r = int(row["riyaziyyat"])
            f = int(row["fizika"])
            i = int(row["informatika"])

        except (ValueError, TypeError):
            print(f"{line}-cü sətir keçildi: bal düzgün deyil")
            continue

        average = (r + f + i) / 3

        print(f'{row["ad"]} orta bal: {average:.2f}')
        print(f'{row["ad"]} qiyməti: {get_grade(average)}')

        scores = {
            "riyaziyyat": r,
            "fizika": f,
            "informatika": i
        }

        for subject, score in scores.items():
            if score > max_scores[subject][0]:
                max_scores[subject] = [score, row["ad"]]

        group = row["qrup"]

        if group not in group_average:
            group_average[group] = 0
            group_count[group] = 0

        group_average[group] += average
        group_count[group] += 1

    print("\n--- Fənlər üzrə ən yüksək ballar ---")

    for subject, result in max_scores.items():
        print(f"{subject}: {result[1]} - {result[0]}")

    print("\n--- Qrupların orta balları ---")

    for group in group_average:
        average = group_average[group] / group_count[group]
        print(f"{group}: {average:.2f}")
