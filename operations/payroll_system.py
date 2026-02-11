import sqlite3
import pandas as pd
import logging
from datetime import datetime

# ---------- Logging Setup ----------
logging.basicConfig(
    filename="payroll.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------- Database Setup ----------
def init_db():
    conn = sqlite3.connect("payroll.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT,
            salary_per_day REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            emp_id INTEGER,
            date TEXT,
            status TEXT,
            FOREIGN KEY(emp_id) REFERENCES employees(id)
        )
    """)

    conn.commit()
    conn.close()


# ---------- Add Employee ----------
def add_employee(emp_id, name, salary_per_day):
    conn = sqlite3.connect("payroll.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO employees VALUES (?, ?, ?)",
        (emp_id, name, salary_per_day)
    )

    conn.commit()
    conn.close()
    logging.info(f"Employee added: {name}")


# ---------- Mark Attendance ----------
def mark_attendance(emp_id, status):
    conn = sqlite3.connect("payroll.db")
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "INSERT INTO attendance VALUES (?, ?, ?)",
        (emp_id, today, status)
    )

    conn.commit()
    conn.close()
    logging.info(f"Attendance marked for employee {emp_id}")


# ---------- Calculate Payroll ----------
def calculate_payroll(emp_id):
    conn = sqlite3.connect("payroll.db")
    cursor = conn.cursor()

    cursor.execute("SELECT salary_per_day FROM employees WHERE id=?", (emp_id,))
    result = cursor.fetchone()

    if not result:
        print("Employee not found.")
        return

    salary_per_day = result[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance WHERE emp_id=? AND status='Present'",
        (emp_id,)
    )
    days_present = cursor.fetchone()[0]

    total_salary = salary_per_day * days_present

    conn.close()
    logging.info(f"Payroll calculated for employee {emp_id}")

    return total_salary


# ---------- Generate Report ----------
def generate_report():
    conn = sqlite3.connect("payroll.db")

    query = """
    SELECT e.id, e.name, e.salary_per_day,
           COUNT(a.status) as days_present,
           e.salary_per_day * COUNT(a.status) as total_salary
    FROM employees e
    LEFT JOIN attendance a
    ON e.id = a.emp_id AND a.status='Present'
    GROUP BY e.id
    """

    df = pd.read_sql_query(query, conn)
    print(df)

    df.to_csv("payroll_report.csv", index=False)
    logging.info("Payroll report generated")

    conn.close()


# ---------- Menu ----------
def main():
    init_db()

    while True:
        print("\n=== Employee Payroll System ===")
        print("1. Add Employee")
        print("2. Mark Attendance")
        print("3. Calculate Payroll")
        print("4. Generate Report")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            emp_id = int(input("Employee ID: "))
            name = input("Name: ")
            salary = float(input("Salary per day: "))
            add_employee(emp_id, name, salary)

        elif choice == "2":
            emp_id = int(input("Employee ID: "))
            status = input("Status (Present/Absent): ")
            mark_attendance(emp_id, status)

        elif choice == "3":
            emp_id = int(input("Employee ID: "))
            salary = calculate_payroll(emp_id)
            if salary is not None:
                print(f"Total Salary: ₹{salary:.2f}")

        elif choice == "4":
            generate_report()

        elif choice == "5":
            print("Exiting system.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
