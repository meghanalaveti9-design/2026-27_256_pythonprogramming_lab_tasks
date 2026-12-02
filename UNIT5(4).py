class Student:
    def __init__(self):
        self._name = "Meghana"
        self.__marks = 90

    def display(self):
        print("Name:", self._name)
        print("Marks:", self.__marks)

s = Student()
s.display()