class Student:
    school = "NRI University"

    def instance_method(self):
        print("Instance Method")

    @classmethod
    def class_method(cls):
        print("Class Method:", cls.school)

    @staticmethod
    def static_method():
        print("Static Method")

s = Student()

s.instance_method()
Student.class_method()
Student.static_method()