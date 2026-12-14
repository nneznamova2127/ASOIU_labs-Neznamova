import argparse
from collections.abc import Callable

from lab_python_oop.report import format_report


def main(argv: list[str] | None = None, *, write: Callable[[str], None] = print) -> None:
    parser = argparse.ArgumentParser(description="Вычисление площадей фигур")
    parser.add_argument("n", type=int, metavar="N", help="номер по списку группы")
    n = parser.parse_args(argv).n
    try:
        report = format_report(n)
    except ValueError as error:
        parser.error(str(error))
    write(report)


if __name__ == "__main__":
    main()
