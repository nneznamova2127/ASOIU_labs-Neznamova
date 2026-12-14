from tabulate import tabulate

from .circle import Circle
from .rectangle import Rectangle
from .square import Square


def build_figures(n: int) -> tuple[Rectangle, Circle, Square]:
    if n <= 0:
        raise ValueError("номер по списку группы должен быть положительным")
    return Rectangle(n, n, "синий"), Circle(n, "зелёный"), Square(n, "красный")


def format_report(n: int) -> str:
    rows = [[repr(figure)] for figure in build_figures(n)]
    table = tabulate(rows, headers=["Сведения о фигурах"], tablefmt="grid")
    return "Номер варианта: {}\n{}".format(n, table)
