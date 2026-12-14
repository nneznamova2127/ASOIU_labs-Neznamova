import subprocess
import sys
from pathlib import Path

from behave import given, then, when


@given("выбран способ {method:w} и расстояние {distance:d} км")
def set_delivery(context, method, distance):
    context.method = method
    context.distance = distance


@when("я запускаю расчёт")
def run_delivery(context):
    project_dir = Path(__file__).resolve().parents[2]
    context.result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", "delivery.py",
         context.method, str(context.distance)],
        cwd=project_dir,
        capture_output=True,
        encoding="utf-8",
        timeout=10,
        check=False,
    )


@then("программа завершается с кодом {code:d}")
def check_status(context, code):
    assert context.result.returncode == code, context.result.stderr


@then("стоимость составляет {price:d} руб.")
def check_price(context, price):
    assert context.result.stdout.strip() == f"Стоимость доставки: {price} руб."


@then('появляется сообщение "{message}"')
def check_message(context, message):
    assert message in context.result.stderr, context.result.stderr


@then("стоимость не выводится")
def check_no_output(context):
    assert context.result.stdout == "", context.result.stdout
