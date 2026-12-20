class Employee:
    def __init__(self, name):
        self.name = name
    def describe(self):
        return f"Employee Name: {self.name}"

class Manager(Employee):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department
    
    def describe(self):
        return f"{super().describe()}, Position: Manager"

emp = Employee("Jordan Lee")
mgr = Manager("Alex Rivera", "Engineering")

print("Employee description:", emp.describe())
print("Manager description: ", mgr.describe())