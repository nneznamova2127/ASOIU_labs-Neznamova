import subprocess
import sys
from pathlib import Path

from behave import given, then, when


@given("выбран вариант {n:d}")
def set_variant(context, n):
    context.variant = n


@when("я запускаю программу")
def run_program(context):
    project_dir = Path(__file__).resolve().parents[2]
    context.result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", "main.py", str(context.variant)],
        cwd=project_dir,
        capture_output=True,
        encoding="utf-8",
        timeout=10,
        check=False,
    )


@then("программа завершается с кодом {code:d}")
def check_exit_status(context, code):
    assert context.result.returncode == code, context.result.stderr


@then('в отчёте есть строка "{text}"')
def check_report_line(context, text):
    assert text in context.result.stdout, context.result.stdout


@then('появляется сообщение "{message}"')
def check_error_message(context, message):
    assert message in context.result.stderr, context.result.stderr


@then("отчёт не выводится")
def check_no_report(context):
    assert context.result.stdout == "", context.result.stdout
