from unittest.mock import Mock

import pytest

from lab_python_oop.circle import Circle
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.report import build_figures, format_report
from lab_python_oop.square import Square
from main import main


def test_factory_uses_variant_for_dimensions_and_colors():
    rectangle, circle, square = build_figures(3)

    assert type(rectangle) is Rectangle
    assert (rectangle.width, rectangle.height, rectangle.color.value) == (
        3, 3, "синий"
    )
    assert type(circle) is Circle
    assert (circle.radius, circle.color.value) == (3, "зелёный")
    assert type(square) is Square
    assert (square.width, square.height, square.color.value) == (
        3, 3, "красный"
    )


def test_report_contains_variant_and_areas():
    report = format_report(2)

    assert report.startswith("Номер варианта: 2\n")
    assert "Прямоугольник: ширина 2, высота 2, цвет синий, площадь 4.00" in report
    assert "Круг: радиус 2, цвет зелёный, площадь 12.57" in report
    assert "Квадрат: сторона 2, цвет красный, площадь 4.00" in report


def test_factory_rejects_zero():
    with pytest.raises(ValueError, match="номер по списку группы"):
        build_figures(0)


def test_main_sends_report_to_writer_once():
    writer = Mock()

    main(["2"], write=writer)

    writer.assert_called_once_with(format_report(2))


def test_main_skips_writer_for_invalid_variant(capsys):
    writer = Mock()

    with pytest.raises(SystemExit) as error:
        main(["0"], write=writer)

    assert error.value.code == 2
    assert "номер по списку группы должен быть положительным" in capsys.readouterr().err
    writer.assert_not_called()
