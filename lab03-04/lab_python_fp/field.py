# Пример:
# goods = [
#    {'title': 'Ковер', 'price': 2000, 'color': 'green'},
#    {'title': 'Диван для отдыха', 'price': 5300, 'color': 'black'}
# ]
# field(goods, 'title') должен выдавать 'Ковер', 'Диван для отдыха'
# field(goods, 'title', 'price') должен выдавать {'title': 'Ковер', 'price': 2000}, {'title': 'Диван для отдыха', 'price': 5300}

def field(items, *args):
    assert len(args) > 0
    if len(args) == 1:
        # Один аргумент: выдаём только значения поля, пропуская None
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        # Несколько аргументов: выдаём словари из непустых полей,
        # элемент целиком пропускается, если все поля равны None
        for item in items:
            result = {key: item[key] for key in args if item.get(key) is not None}
            if result:
                yield result


if __name__ == '__main__':
    goods = [
        {'title': 'Ковер', 'price': 2000, 'color': 'green'},
        {'title': 'Диван для отдыха', 'color': 'black'},
        {'title': 'Стол', 'price': None, 'color': 'brown'},
        {'title': None, 'price': None, 'color': 'white'},
        {'price': 300, 'color': None},
    ]

    print("field(goods, 'title'):")
    print(list(field(goods, 'title')))

    print("field(goods, 'price'):")
    print(list(field(goods, 'price')))

    print("field(goods, 'title', 'price'):")
    for item in field(goods, 'title', 'price'):
        print(item)
