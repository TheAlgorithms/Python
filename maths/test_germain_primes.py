import pytest

from maths.germain_primes import is_germain_prime, is_safe_prime


@pytest.mark.parametrize("function", [is_germain_prime, is_safe_prime])
def test_boolean_inputs_are_rejected(function) -> None:
    with pytest.raises(TypeError, match="positive integer"):
        function(True)
    with pytest.raises(TypeError, match="positive integer"):
        function(False)
