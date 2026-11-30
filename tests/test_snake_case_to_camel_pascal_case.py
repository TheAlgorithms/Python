import pytest

from strings.snake_case_to_camel_pascal_case import snake_to_camel_case


@pytest.mark.parametrize(
    ("value", "use_pascal", "expected"),
    [
        ("some__string", False, "someString"),
        ("some__string", True, "SomeString"),
        ("_leading", True, "Leading"),
        ("trailing_", False, "trailing"),
    ],
)
def test_snake_to_camel_case_ignores_empty_segments(
    value: str, use_pascal: bool, expected: str
) -> None:
    assert snake_to_camel_case(value, use_pascal=use_pascal) == expected
