from .figure import Figure
from .figure_color import FigureColor


class Rectangle(Figure):
    name = "Прямоугольник"

    def __init__(self, width: float, height: float, color: str) -> None:
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    def area(self) -> float:
        return self.width * self.height

    def __repr__(self) -> str:
        return ("{}: ширина {:g}, высота {:g}, цвет {}, площадь {:.2f}"
                .format(self.get_name(), self.width, self.height,
                        self.color.value, self.area()))
