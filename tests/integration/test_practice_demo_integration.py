import pytest
from click.testing import CliRunner

from practice_demo.practice_demo import hello_world
from practice_demo.scripts.practice_demo_script import factorize_cli


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


def test_factorize_cli():
    result = CliRunner().invoke(factorize_cli, ["360"])
    assert result.exit_code == 0
    assert "360 = 2 x 2 x 2 x 3 x 3 x 5" in result.output


def test_factorize_cli_rejects_small_number():
    result = CliRunner().invoke(factorize_cli, ["1"])
    assert result.exit_code != 0
