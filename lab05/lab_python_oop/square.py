from .rectangle import Rectangle


class Square(Rectangle):
    name = "Квадрат"

    def __init__(self, side: float, color: str) -> None:
        super().__init__(side, side, color)

    def __repr__(self) -> str:
        return ("{}: сторона {:g}, цвет {}, площадь {:.2f}"
                .format(self.get_name(), self.width, self.color.value,
                        self.area()))
