class Animal:
    def eat(self):
        print("Animal is eating")

def bark(self):
    print("Dog is barking")

Dog = type(
    "Dog",
    (Animal,),
    {
        "bark": bark
    }
)

d = Dog()

d.eat()
d.bark()

print(isinstance(d, Dog))
print(isinstance(d, Animal))