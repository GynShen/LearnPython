import pytest
from C6L14 import get_server_size_in_bits

run_cases = [
    ("1", 8),
    ("110", 48),
    ("1010", 80),
]

submit_cases = [
    pytest.param("0", 0, marks=pytest.mark.submit),
    pytest.param("00001111", 120, marks=pytest.mark.submit),
    pytest.param("10000000000", 8192, marks=pytest.mark.submit),
]


@pytest.mark.parametrize(("binary_string", "expected_output"), run_cases + submit_cases)
def test_get_server_size_in_bits(binary_string, expected_output):
    print("\n---------------------------------")
    print(f'Input: "{binary_string}"')
    result = get_server_size_in_bits(binary_string)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
