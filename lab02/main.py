import argparse

from tabulate import tabulate

from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square


def main() -> None:
    parser = argparse.ArgumentParser(description="Вычисление площадей фигур")
    parser.add_argument("n", type=int, metavar="N", help="номер по списку группы")
    n = parser.parse_args().n
    if n <= 0:
        parser.error("номер по списку группы должен быть положительным")

    figures = [
        Rectangle(n, n, "синий"),
        Circle(n, "зелёный"),
        Square(n, "красный"),
    ]
    print("Номер варианта: {}".format(n))
    print(tabulate([[repr(figure)] for figure in figures],
                   headers=["Сведения о фигурах"], tablefmt="grid"))


if __name__ == "__main__":
    main()
