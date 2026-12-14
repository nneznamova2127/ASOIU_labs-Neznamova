import math

from .figure import Figure
from .figure_color import FigureColor


class Circle(Figure):
    name = "Круг"

    def __init__(self, radius: float, color: str) -> None:
        self.radius = radius
        self.color = FigureColor(color)

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def __repr__(self) -> str:
        return ("{}: радиус {:g}, цвет {}, площадь {:.2f}"
                .format(self.get_name(), self.radius, self.color.value,
                        self.area()))
