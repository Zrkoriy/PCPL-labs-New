from time import perf_counter, sleep
from contextlib import contextmanager


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, *args):
        print("time:", perf_counter() - self.start)


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print("time:", perf_counter() - start)


if __name__ == "__main__":
    with cm_timer_1():
        sleep(0.5)
    with cm_timer_2():
        sleep(0.5)
