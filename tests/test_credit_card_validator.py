import pytest

from strings.credit_card_validator import validate_credit_card_number


@pytest.mark.parametrize(
    "card_number",
    ["4\u00b2" + "1" * 14, "4\u2464" + "1" * 14],
)
def test_non_decimal_digits_are_rejected(
    card_number: str, capsys: pytest.CaptureFixture[str]
) -> None:
    assert validate_credit_card_number(card_number) is False
    assert "nonnumerical characters" in capsys.readouterr().out
