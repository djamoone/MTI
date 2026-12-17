class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)


s = Student("Ahmed", 22)

print("vars():")
print(vars(s))

print("\ndir():")
print(dir(s))