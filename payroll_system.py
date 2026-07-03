import csv
import os

DATA_FILE = "payroll.csv"
FIELDNAMES = ["emp_id", "name", "basic_salary", "hours_overtime"]

OVERTIME_RATE = 200
TAX_RATE = 0.1


def load_employees():
    employees = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["basic_salary"] = float(row["basic_salary"])
                row["hours_overtime"] = float(row["hours_overtime"])
                employees.append(row)
    return employees


def save_employees(employees):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(employees)


def next_id(employees):
    if not employees:
        return 1
    return max(int(e["emp_id"]) for e in employees) + 1


def find_employee(employees, emp_id):
    for e in employees:
        if e["emp_id"] == emp_id:
            return e
    return None


def add_employee(employees):
    name = input("Name: ").strip()
    try:
        basic_salary = float(input("Basic salary: ").strip())
    except ValueError:
        print("Invalid amount.")
        return
    employee = {"emp_id": str(next_id(employees)), "name": name,
                "basic_salary": basic_salary, "hours_overtime": 0}
    employees.append(employee)
    save_employees(employees)
    print(f"Employee added with ID {employee['emp_id']}.")


def log_overtime(employees):
    emp_id = input("Employee ID: ").strip()
    employee = find_employee(employees, emp_id)
    if not employee:
        print("No such employee.")
        return
    try:
        hours = float(input("Overtime hours: ").strip())
    except ValueError:
        print("Invalid hours.")
        return
    employee["hours_overtime"] += hours
    save_employees(employees)
    print("Overtime logged.")


def compute_payslip(employee):
    overtime_pay = employee["hours_overtime"] * OVERTIME_RATE
    gross = employee["basic_salary"] + overtime_pay
    tax = gross * TAX_RATE
    net = gross - tax
    return overtime_pay, gross, tax, net


def generate_payslip(employees):
    emp_id = input("Employee ID: ").strip()
    employee = find_employee(employees, emp_id)
    if not employee:
        print("No such employee.")
        return
    overtime_pay, gross, tax, net = compute_payslip(employee)
    print(f"Name: {employee['name']}")
    print(f"Basic salary: {employee['basic_salary']:.2f}")
    print(f"Overtime pay: {overtime_pay:.2f}")
    print(f"Gross: {gross:.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"Net pay: {net:.2f}")


def list_employees(employees):
    if not employees:
        print("No employees yet.")
        return
    for e in employees:
        print(f"{e['emp_id']} | {e['name']} | {e['basic_salary']:.2f} | OT hrs: {e['hours_overtime']}")


MENU = """
1. Add employee
2. Log overtime
3. Generate payslip
4. List employees
5. Exit
"""


def main():
    employees = load_employees()
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            log_overtime(employees)
        elif choice == "3":
            generate_payslip(employees)
        elif choice == "4":
            list_employees(employees)
        elif choice == "5":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
