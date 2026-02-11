import unittest
from payroll_system import calculate_payroll, init_db, add_employee, mark_attendance

class TestPayroll(unittest.TestCase):

    def setUp(self):
        init_db()
        add_employee(1, "TestUser", 1000)
        mark_attendance(1, "Present")
        mark_attendance(1, "Present")

    def test_payroll_calculation(self):
        salary = calculate_payroll(1)
        self.assertEqual(salary, 2000)

if __name__ == "__main__":
    unittest.main()
