class Animal:
    def __init__(self, name, soud):
        self.name = name
        self.sound = soud

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Meow")
    
    def speak(self):
        return f"{self.name} says {self.sound}"

print(Cat("Whiskers").speak()) 