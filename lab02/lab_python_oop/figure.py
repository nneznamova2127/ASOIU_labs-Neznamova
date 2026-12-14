from abc import ABC, abstractmethod


class Figure(ABC):
    name = "Геометрическая фигура"

    @classmethod
    def get_name(cls) -> str:
        return cls.name

    @abstractmethod
    def area(self) -> float:
        pass
