import sys
import math


# Читаем коэффициент из командной строки или с клавиатуры
def get_coef(index, prompt):
    if index < len(sys.argv):
        coef_str = sys.argv[index]
    else:
        coef_str = input(prompt)
    # пока значение некорректное, вводим повторно
    while True:
        try:
            return float(coef_str)
        except ValueError:
            print(f'Некорректное значение "{coef_str}", повторите ввод')
            coef_str = input(prompt)


# Находим x из уравнения x^2 = t
def get_roots_from_t(t):
    if t > 0:
        return [math.sqrt(t), -math.sqrt(t)]
    elif t == 0:
        return [0.0]
    else:
        return []


# Дискриминант и корни уравнения A*x^4 + B*x^2 + C = 0
def get_roots(a, b, c):
    roots = []
    D = b * b - 4 * a * c
    if D == 0:
        roots = get_roots_from_t(-b / (2 * a))
    elif D > 0:
        t1 = (-b + math.sqrt(D)) / (2 * a)
        t2 = (-b - math.sqrt(D)) / (2 * a)
        roots = get_roots_from_t(t1) + get_roots_from_t(t2)
    return D, roots


def main():
    a = get_coef(1, 'Введите коэффициент A: ')
    b = get_coef(2, 'Введите коэффициент B: ')
    c = get_coef(3, 'Введите коэффициент C: ')
    if a == 0:
        print('Коэффициент A равен 0, уравнение не является биквадратным')
        return
    D, roots = get_roots(a, b, c)
    print('Дискриминант D =', D)
    if len(roots) == 0:
        print('Действительных корней нет')
    else:
        print('Количество корней:', len(roots))
        for i in range(len(roots)):
            print('x' + str(i + 1), '=', roots[i])


# Пример запуска: python biquadratic.py 1 -5 4
if __name__ == '__main__':
    main()
