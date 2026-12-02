class Student:
    name = "Meghana"
    age = 18

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Create object
s = Student()

# Access attributes and method
print(s.name)
print(s.age)
s.display()