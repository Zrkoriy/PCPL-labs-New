import sys
from math import sqrt, isfinite


def read(name, i):
    value = sys.argv[i] if len(sys.argv) > i else None
    while True:
        try:
            n = float(value if value is not None else input(name + ": "))
            if isfinite(n):
                return n
        except ValueError:
            pass
        print("Некорректное число")
        value = None


def solve(a, b, c):
    d = b*b - 4*a*c
    print("D =", d)
    match (a, b, c):
        case (0, 0, 0):
            print("Любое число")
            return
        case (0, 0, _):
            ys = []
        case (0, _, _):
            ys = [-c/b]
        case _ if d < 0:
            ys = []
        case _:
            ys = [(-b+sqrt(d))/(2*a), (-b-sqrt(d))/(2*a)]
    roots = sorted({x for y in ys if y >= 0 for x in (sqrt(y), -sqrt(y))})
    print("Корни:", roots) if roots else print("Корней нет")


if __name__ == "__main__":
    solve(*map(lambda p: read(*p), zip("ABC", range(1, 4))))
