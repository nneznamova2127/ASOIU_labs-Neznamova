import argparse
from typing import Protocol


class DeliveryStrategy(Protocol):
    def cost(self, distance_km: int) -> int: ...


class Pickup:
    def cost(self, distance_km: int) -> int:
        return 0


class CourierDelivery:
    def cost(self, distance_km: int) -> int:
        return 150 + 20 * distance_km


class DeliveryCalculator:
    def __init__(self, strategy: DeliveryStrategy) -> None:
        self._strategy = strategy

    def price(self, distance_km: int) -> int:
        if distance_km < 0:
            raise ValueError("Расстояние не может быть отрицательным")
        return self._strategy.cost(distance_km)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Расчёт стоимости доставки")
    parser.add_argument("method", choices=("pickup", "courier"))
    parser.add_argument("distance", type=int, help="расстояние в целых километрах")
    args = parser.parse_args(argv)
    strategies = {"pickup": Pickup(), "courier": CourierDelivery()}
    calculator = DeliveryCalculator(strategies[args.method])
    try:
        price = calculator.price(args.distance)
    except ValueError as error:
        parser.error(str(error))
    print(f"Стоимость доставки: {price} руб.")


if __name__ == "__main__":
    main()
