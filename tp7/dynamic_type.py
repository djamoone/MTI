# Creating a class dynamically using type()

def display(self):
    print("Hello", self.name)

Person = type(
    "Person",
    (),
    {
        "name": "Ahmed",
        "display": display
    }
)

p = Person()

print(type(p))

p.display()