class Base:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return f"Hello, I am {self.name}."
        
class Subclass(Base):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class SecondSubclass(Base):
    def __init__(self, name, age, hobby):
        super().__init__(name)
        self.age = age
        self.hobby = hobby

    def greet(self):
        return f"{super().greet()} My hobby is {self.hobby}."

base_obj = Base("Sam")
sub_obj = Subclass("Alice", 30)
second_sub_obj = SecondSubclass("Bob", 25, "cycling")

print(base_obj.greet())
print(sub_obj.greet())
print(second_sub_obj.greet())

# Check object membership with isinstance()
print("sub_obj is Subclass:", isinstance(sub_obj, Subclass))
print("sub_obj is Base:", isinstance(sub_obj, Base))
print("second_sub_obj is Subclass:", isinstance(second_sub_obj, Subclass))
print("second_sub_obj is Base:", isinstance(second_sub_obj, Base))

# Check class inheritance relationships with issubclass()
print("Subclass inherits from Base:", issubclass(Subclass, Base))
print("SecondSubclass inherits from Base:", issubclass(SecondSubclass, Base))
print("SecondSubclass inherits from Subclass:", issubclass(SecondSubclass, Subclass))

# Print Method Resolution Order (MRO)
print("Base MRO:", Base.mro())
print("Subclass MRO:", Subclass.mro())
print("SecondSubclass MRO:", SecondSubclass.mro())