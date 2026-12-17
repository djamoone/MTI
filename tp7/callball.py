def hello():
    print("Hello!")


print(callable(hello))

x = 10

print(callable(x))


class Calculator:
    def __call__(self, a, b):
        return a + b


calc = Calculator()

print(callable(calc))

print(calc(10, 20))