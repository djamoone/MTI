class Student:
    def __init__(self, name):
        self.name = name


def say_hello(self):
    print("Hello", self.name)


# Add method dynamically to the class
Student.say_hello = say_hello

s = Student("Ahmed")

s.say_hello()

# Add class attribute dynamically
Student.university = "University of Bouira"

print(Student.university)