import unittest

class student:
    def __init__(name, student_id, major, gpa):
        self.name = name
        self.student_id = student_id
        self.major = major
        self.gpa = gpa

    def get_name(self):
        return self.name
        
    def get_gpa(self):
        return self.gpa
        
    def set_major(self, new_major):
        self.major = new_major
        
    def set_gpa(self, new_gpa):
        if 0.0 <= new_gpa <= 4.0:
            self.gpa = new_gpa
        else:
            print(f"Invalid GPA ({new_gpa}). GPA must be between 0.0 and 4.0.")
            
    def display_info():
        print(
            self.student_id,
            self.name,
            self.major,
            self.gpa,
        )
if __name__ == "__main__":
    student()

class TestStudentClass(unittest.TestCase):
    
    def setUp(self):
        self.student1 = Student("Alice Smith", "S1001", "Computer Science", 3.8)
        self.student2 = Student("Bob Jones", "S1002", "Mathematics", 3.5)
        self.student3 = Student("Charlie Brown", "S1003", "History", 3.2)

    def test_initialization_and_getters(self):
        self.assertEqual(self.student1.get_name(), "Alice Smith")
        self.assertEqual(self.student1.get_gpa(), 3.8)
        self.assertEqual(self.student1.student_id, "S1001")
        self.assertEqual(self.student1.major, "Computer Science")

    def test_set_major(self):
        self.student1.set_major("Data Science")
        self.assertEqual(self.student1.major, "Data Science")

    def test_valid_gpa_update(self):
        self.student1.set_gpa(3.9)
        self.assertEqual(self.student1.get_gpa(), 3.9)

    def test_invalid_gpa_above_limit(self):
        initial_gpa = self.student1.get_gpa()
        self.student1.set_gpa(4.5)
        self.assertEqual(self.student1.get_gpa(), initial_gpa)

    def test_invalid_gpa_below_limit(self):
        initial_gpa = self.student2.get_gpa()
        self.student2.set_gpa(-0.1)
        self.assertEqual(self.student2.get_gpa(), initial_gpa)

    def test_instance_independence(self):
        self.student1.set_major("Physics")
        self.student1.set_gpa(4.0)
        
        self.assertEqual(self.student2.major, "Mathematics")
        self.assertEqual(self.student2.get_gpa(), 3.5)
        
        self.assertEqual(self.student3.major, "History")
        self.assertEqual(self.student3.get_gpa(), 3.2)