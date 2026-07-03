import os

DATA_FILE = "grades.txt"


def load_students():
    students = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                roll, name, subjects_str = line.split("|")
                subjects = {}
                if subjects_str:
                    for pair in subjects_str.split(","):
                        subj, marks = pair.split(":")
                        subjects[subj] = int(marks)
                students[roll] = {"name": name, "subjects": subjects}
    return students


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        for roll, data in students.items():
            subjects_str = ",".join(f"{s}:{m}" for s, m in data["subjects"].items())
            f.write(f"{roll}|{data['name']}|{subjects_str}\n")


def add_student(students):
    roll = input("Roll number: ").strip()
    if roll in students:
        print("Already exists.")
        return
    name = input("Name: ").strip()
    students[roll] = {"name": name, "subjects": {}}
    save_students(students)
    print("Student added.")


def add_marks(students):
    roll = input("Roll number: ").strip()
    if roll not in students:
        print("No such student.")
        return
    subject = input("Subject: ").strip()
    try:
        marks = int(input("Marks: ").strip())
    except ValueError:
        print("Invalid marks.")
        return
    students[roll]["subjects"][subject] = marks
    save_students(students)
    print("Marks recorded.")


def compute_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    return "F"


def student_report(students):
    roll = input("Roll number: ").strip()
    student = students.get(roll)
    if not student:
        print("No such student.")
        return
    subjects = student["subjects"]
    if not subjects:
        print("No marks recorded.")
        return
    for subj, marks in subjects.items():
        print(f"{subj}: {marks}")
    avg = sum(subjects.values()) / len(subjects)
    print(f"Average: {avg:.2f}")
    print(f"Grade: {compute_grade(avg)}")


def class_summary(students):
    if not students:
        print("No students yet.")
        return
    for roll, data in students.items():
        subjects = data["subjects"]
        avg = sum(subjects.values()) / len(subjects) if subjects else 0
        print(f"{roll} | {data['name']} | {avg:.2f} | {compute_grade(avg)}")


MENU = """
1. Add student
2. Add marks
3. Student report
4. Class summary
5. Exit
"""


def main():
    students = load_students()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_marks(students)
        elif choice == "3":
            student_report(students)
        elif choice == "4":
            class_summary(students)
        elif choice == "5":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
