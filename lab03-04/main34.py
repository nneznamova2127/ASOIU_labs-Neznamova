
import json
import random
import sys
import time
from contextlib import contextmanager
from datetime import datetime
from functools import wraps


def field(items, *args):

    assert len(args) > 0

    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {key: item.get(key) for key in args if item.get(key) is not None}
            if result:
                yield result


def gen_random(num_count, begin, end):
    """Генератор случайных чисел в диапазоне [begin, end]."""
    for _ in range(num_count):
        yield random.randint(begin, end)


class Unique(object):
    """Итератор, пропускающий дубликаты."""

    def __init__(self, items, **kwargs):
        self.ignore_case = kwargs.get("ignore_case", False)
        self.items = iter(items)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            item = next(self.items)
            key = item.lower() if self.ignore_case and isinstance(item, str) else item
            if key not in self.seen:
                self.seen.add(key)
                return item

    next = __next__



def sort_by_abs(data):
    """Сортировка по модулю в порядке убывания — без lambda."""
    return sorted(data, key=abs, reverse=True)


def sort_by_abs_lambda(data):
    """Сортировка по модулю в порядке убывания — с lambda."""
    return sorted(data, key=lambda x: abs(x), reverse=True)


def print_result(func):
    """Декоратор, печатающий имя функции и её результат."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)
        if isinstance(result, list):
            for item in result:
                print(item)
        elif isinstance(result, dict):
            for key, value in result.items():
                print(f"{key} = {value}")
        else:
            print(result)
        return result

    return wrapper


class cm_timer_1:
    """Контекстный менеджер на основе класса."""

    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start
        print(f"time: {elapsed:.1f}")


@contextmanager
def cm_timer_2():
    """Контекстный менеджер на основе contextlib."""
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"time: {elapsed:.1f}")


# ============================================================
# Задача 7. Обработка данных о вакансиях (аналог файла process_data.py)
# ============================================================
# Небольшой встроенный набор данных — замена data_light.json,
# чтобы всё работало в одном файле без внешних зависимостей.
DATA_LIGHT = [
    {"name": "Программист C#", "salary": 120000},
    {"name": "программист Python", "salary": 150000},
    {"name": "Программист Java", "salary": 130000},
    {"name": "Менеджер", "salary": 90000},
    {"name": "Программист C++", "salary": 140000},
    {"name": "ПРОГРАММИСТ Python", "salary": 160000},
    {"name": "Аналитик", "salary": 110000},
]


@print_result
def f1(arg):
    """Сортированный список профессий без повторений (без учёта регистра)."""
    return sorted({item["name"] for item in arg}, key=str.lower)


@print_result
def f2(arg):
    """Фильтр: только профессии, начинающиеся со слова «программист»."""
    return list(filter(lambda x: x.lower().startswith("программист"), arg))


@print_result
def f3(arg):
    """Добавить «с опытом Python» к каждой специальности."""
    return list(map(lambda x: f"{x} с опытом Python", arg))


@print_result
def f4(arg):
    """Сгенерировать зарплату от 100 000 до 200 000 и присоединить к названию."""
    salaries = [random.randint(100000, 200000) for _ in arg]
    return [f"{name}, зарплата {sal} руб." for name, sal in zip(arg, salaries)]


# ============================================================
# Демонстрация всех задач
# ============================================================
def demo_task1():
    print("=" * 60)
    print("Задача 1. Генератор field")
    print("=" * 60)

    goods = [
        {"title": "Ковер", "price": 2000, "color": "green"},
        {"title": "Диван для отдыха", "color": "black"},
    ]

    print("field(goods, 'title'):")
    print(list(field(goods, "title")))

    print("\nfield(goods, 'title', 'price'):")
    print(list(field(goods, "title", "price")))


def demo_task2():
    print("\n" + "=" * 60)
    print("Задача 2. Генератор gen_random")
    print("=" * 60)

    print("gen_random(5, 1, 3):")
    print(list(gen_random(5, 1, 3)))


def demo_task3():
    print("\n" + "=" * 60)
    print("Задача 3. Итератор Unique")
    print("=" * 60)

    data1 = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print("Unique([1,1,1,1,1,2,2,2,2,2]):")
    print(list(Unique(data1)))

    data2 = gen_random(10, 1, 3)
    print("\nUnique(gen_random(10, 1, 3)):")
    print(list(Unique(data2)))

    data3 = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print("\nUnique(['a','A','b','B','a','A','b','B']):")
    print(list(Unique(data3)))

    print("\nUnique([...], ignore_case=True):")
    print(list(Unique(data3, ignore_case=True)))


def demo_task4():
    print("\n" + "=" * 60)
    print("Задача 4. Сортировка по модулю")
    print("=" * 60)

    data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
    print("Исходный массив:", data)
    print("Без lambda:", sort_by_abs(data))
    print("С lambda:  ", sort_by_abs_lambda(data))


def demo_task5():
    print("\n" + "=" * 60)
    print("Задача 5. Декоратор print_result")
    print("=" * 60)

    @print_result
    def test_1():
        return 1

    @print_result
    def test_2():
        return "iu5"

    @print_result
    def test_3():
        return {"a": 1, "b": 2}

    @print_result
    def test_4():
        return [1, 2]

    print("!!!!!!!!")
    test_1()
    test_2()
    test_3()
    test_4()


def demo_task6():
    print("\n" + "=" * 60)
    print("Задача 6. Контекстные менеджеры cm_timer")
    print("=" * 60)

    with cm_timer_1():
        time.sleep(1.5)

    with cm_timer_2():
        time.sleep(1.5)


def demo_task7():
    print("\n" + "=" * 60)
    print("Задача 7. Обработка данных о вакансиях")
    print("=" * 60)

    with cm_timer_1():
        f4(f3(f2(f1(DATA_LIGHT))))


# ============================================================
# Точка входа
# ============================================================
if __name__ == "__main__":
    demo_task1()
    demo_task2()
    demo_task3()
    demo_task4()
    demo_task5()
    demo_task6()
    demo_task7()