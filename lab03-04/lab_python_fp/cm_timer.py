from contextlib import contextmanager
from time import perf_counter, sleep


# Способ 1: контекстный менеджер на основе класса
class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print('time: {:.3f}'.format(perf_counter() - self.start))
        # Исключения из блока кода не подавляются
        return False


# Способ 2: контекстный менеджер с использованием библиотеки contextlib
@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        print('time: {:.3f}'.format(perf_counter() - start))


if __name__ == '__main__':
    print('cm_timer_1, sleep(5.5):')
    with cm_timer_1():
        sleep(5.5)

    print('cm_timer_2, sleep(5.5):')
    with cm_timer_2():
        sleep(5.5)
