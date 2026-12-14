import unittest

from .circle import Circle
from .figure import Figure
from .figure_color import FigureColor
from .rectangle import Rectangle
from .square import Square


class TestFigures(unittest.TestCase):
    def test_figure_is_abstract(self):
        with self.assertRaises(TypeError):
            Figure()

    def test_rectangle(self):
        rectangle = Rectangle(3, 5, "синий")
        self.assertEqual(rectangle.area(), 15)
        self.assertEqual(Rectangle.get_name(), "Прямоугольник")
        self.assertIsInstance(rectangle.color, FigureColor)
        self.assertIn("ширина 3, высота 5, цвет синий, площадь 15.00",
                      repr(rectangle))

    def test_circle(self):
        circle = Circle(2, "зелёный")
        self.assertAlmostEqual(circle.area(), 12.566370614359172)
        self.assertEqual(Circle.get_name(), "Круг")
        self.assertIsInstance(circle.color, FigureColor)
        self.assertIn("радиус 2, цвет зелёный, площадь 12.57", repr(circle))

    def test_square(self):
        square = Square(4, "красный")
        self.assertIsInstance(square, Rectangle)
        self.assertEqual((square.width, square.height), (4, 4))
        self.assertEqual(square.area(), 16)
        self.assertEqual(Square.get_name(), "Квадрат")
        self.assertIn("сторона 4, цвет красный, площадь 16.00", repr(square))

    def test_color_property(self):
        color = FigureColor("синий")
        self.assertEqual(color.value, "синий")
        color.value = "красный"
        self.assertEqual(color.value, "красный")
