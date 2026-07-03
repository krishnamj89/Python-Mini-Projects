import csv
import os

DATA_FILE = "grade_management.csv"
FIELDNAMES = ["student_id", "name", "subject", "marks"]


def load_records():
    records = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["marks"] = int(row["marks"])
                records.append(row)
    return records


def save_records(records):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)


def add_record(records):
    student_id = input("Student ID: ").strip()
    name = input("Name: ").strip()
    subject = input("Subject: ").strip()
    try:
        marks = int(input("Marks: ").strip())
    except ValueError:
        print("Invalid marks.")
        return
    records.append({"student_id": student_id, "name": name, "subject": subject, "marks": marks})
    save_records(records)
    print("Record added.")


def student_average(records, student_id):
    marks = [r["marks"] for r in records if r["student_id"] == student_id]
    return sum(marks) / len(marks) if marks else 0


def class_ranking(records):
    if not records:
        print("No records yet.")
        return
    student_ids = sorted(set(r["student_id"] for r in records))
    averages = []
    for sid in student_ids:
        name = next(r["name"] for r in records if r["student_id"] == sid)
        avg = student_average(records, sid)
        averages.append((sid, name, avg))
    averages.sort(key=lambda x: -x[2])
    for rank, (sid, name, avg) in enumerate(averages, start=1):
        print(f"{rank}. {sid} | {name} | {avg:.2f}")


def grade_distribution(records):
    if not records:
        print("No records yet.")
        return
    buckets = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for r in records:
        m = r["marks"]
        if m >= 90:
            buckets["A"] += 1
        elif m >= 75:
            buckets["B"] += 1
        elif m >= 60:
            buckets["C"] += 1
        elif m >= 40:
            buckets["D"] += 1
        else:
            buckets["F"] += 1
    for bucket, count in buckets.items():
        print(f"{bucket}: {count}")


def subject_topper(records):
    subject = input("Subject: ").strip()
    subject_records = [r for r in records if r["subject"].lower() == subject.lower()]
    if not subject_records:
        print("No records for that subject.")
        return
    topper = max(subject_records, key=lambda r: r["marks"])
    print(f"Topper: {topper['name']} with {topper['marks']} marks.")


MENU = """
1. Add marks
2. Class ranking
3. Grade distribution
4. Subject topper
5. Exit
"""


def main():
    records = load_records()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_record(records)
        elif choice == "2":
            class_ranking(records)
        elif choice == "3":
            grade_distribution(records)
        elif choice == "4":
            subject_topper(records)
        elif choice == "5":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
