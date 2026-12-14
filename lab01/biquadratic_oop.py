import sys
import math


# Биквадратное уравнение A*x^4 + B*x^2 + C = 0
class BiquadraticEquation:
    def __init__(self):
        self.a = 0.0
        self.b = 0.0
        self.c = 0.0
        self.D = 0.0
        self.roots = []

    # Читаем коэффициент из командной строки или с клавиатуры
    def get_coef(self, index, prompt):
        if index < len(sys.argv):
            coef_str = sys.argv[index]
        else:
            coef_str = input(prompt)
        while True:
            try:
                return float(coef_str)
            except ValueError:
                print(f'Некорректное значение "{coef_str}", повторите ввод')
                coef_str = input(prompt)

    def get_coefs(self):
        self.a = self.get_coef(1, 'Введите коэффициент A: ')
        self.b = self.get_coef(2, 'Введите коэффициент B: ')
        self.c = self.get_coef(3, 'Введите коэффициент C: ')

    # Находим x из уравнения x^2 = t
    def get_roots_from_t(self, t):
        if t > 0:
            return [math.sqrt(t), -math.sqrt(t)]
        elif t == 0:
            return [0.0]
        else:
            return []

    def calculate_roots(self):
        a, b, c = self.a, self.b, self.c
        self.D = b * b - 4 * a * c
        self.roots = []
        if self.D == 0:
            self.roots = self.get_roots_from_t(-b / (2 * a))
        elif self.D > 0:
            t1 = (-b + math.sqrt(self.D)) / (2 * a)
            t2 = (-b - math.sqrt(self.D)) / (2 * a)
            self.roots = self.get_roots_from_t(t1) + self.get_roots_from_t(t2)

    def print_roots(self):
        print('Дискриминант D =', self.D)
        if len(self.roots) == 0:
            print('Действительных корней нет')
        else:
            print('Количество корней:', len(self.roots))
            for i in range(len(self.roots)):
                print('x' + str(i + 1), '=', self.roots[i])


def main():
    eq = BiquadraticEquation()
    eq.get_coefs()
    if eq.a == 0:
        print('Коэффициент A равен 0, уравнение не является биквадратным')
        return
    eq.calculate_roots()
    eq.print_roots()


# Пример запуска: python biquadratic_oop.py 1 -5 4
if __name__ == '__main__':
    main()
