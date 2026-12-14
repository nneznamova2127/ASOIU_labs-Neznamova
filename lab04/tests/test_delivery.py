from unittest.mock import Mock

import pytest

from delivery import CourierDelivery, DeliveryCalculator, DeliveryStrategy, Pickup


def test_pickup_is_free():
    assert DeliveryCalculator(Pickup()).price(5) == 0


def test_courier_adds_fixed_fee_and_distance_charge():
    calculator = DeliveryCalculator(CourierDelivery())

    assert calculator.price(0) == 150
    assert calculator.price(5) == 250


def test_calculator_calls_supplied_strategy_once():
    strategy = Mock(spec=DeliveryStrategy)
    strategy.cost.return_value = 420

    assert DeliveryCalculator(strategy).price(9) == 420
    strategy.cost.assert_called_once_with(9)


def test_negative_distance_is_rejected_before_strategy_call():
    strategy = Mock(spec=DeliveryStrategy)

    with pytest.raises(ValueError, match="Расстояние не может быть отрицательным"):
        DeliveryCalculator(strategy).price(-1)

    strategy.cost.assert_not_called()
