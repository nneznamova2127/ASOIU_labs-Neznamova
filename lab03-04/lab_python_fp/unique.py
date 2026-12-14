from lab_python_fp.gen_random import gen_random


# Итератор для удаления дубликатов
class Unique(object):
    def __init__(self, items, **kwargs):
        # ignore_case = True  - строки в разном регистре считаются одинаковыми
        # ignore_case = False - строки в разном регистре считаются разными
        # По умолчанию ignore_case = False
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()

    def __next__(self):
        # Когда исходные данные закончатся, next() сам выбросит StopIteration
        while True:
            item = next(self.items)
            key = item.lower() if self.ignore_case and isinstance(item, str) else item
            if key not in self.seen:
                self.seen.add(key)
                # Возвращаем исходное значение, не модифицируя его
                return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    print('Unique({}):'.format(data))
    print(list(Unique(data)))

    print('Unique(gen_random(10, 1, 3)):')
    print(list(Unique(gen_random(10, 1, 3))))

    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print('Unique({}):'.format(data))
    print(list(Unique(data)))
    print('Unique({}, ignore_case=True):'.format(data))
    print(list(Unique(data, ignore_case=True)))
