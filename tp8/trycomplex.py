
from complexit import ComplexIt


def main(args):
    a = ComplexIt(1, 5)
    b = ComplexIt(3, 2)

    print(a)
    print(b)
    print(a + b)
    print(a - b)
    print(a * b)
    print(a / b)

    x = a + 4.5
    y = a + ComplexIt(4.5, 0)

    print(x, y, x == y)

    return 0


if __name__ == '__main__':
    import sys
    sys.exit(main(sys.argv))
