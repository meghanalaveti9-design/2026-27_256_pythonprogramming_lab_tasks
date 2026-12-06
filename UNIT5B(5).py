class Addition:
    def __init__(self, a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a

x = Addition(10)
y = Addition(20)

print("Sum:", x + y)