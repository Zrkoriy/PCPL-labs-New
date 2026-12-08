import sys
from math import sqrt, isfinite


class Equation:
    def __init__(self):
        self.a = self.read("A", 1)
        self.b = self.read("B", 2)
        self.c = self.read("C", 3)

    def read(self, name, i):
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

    def solve(self):
        a, b, c = self.a, self.b, self.c
        d = b*b - 4*a*c
        print("D =", d)
        if a == 0:
            if b == 0:
                print("Любое число" if c == 0 else "Корней нет")
                return
            ys = [-c/b]
        elif d < 0:
            ys = []
        else:
            ys = [(-b+sqrt(d))/(2*a), (-b-sqrt(d))/(2*a)]
        roots = set()
        for y in ys:
            if y >= 0:
                roots.update([sqrt(y), -sqrt(y)])
        print("Корни:", sorted(roots)) if roots else print("Корней нет")


if __name__ == "__main__":
    Equation().solve()
