import pytest
from src.iterators import flat_generator

@pytest.mark.parametrize("input_list, expected", [
    ([['a', 'b'], ['c', 'd']], ['a', 'b', 'c', 'd']),
    ([[1, 2], [3, 4, 5]], [1, 2, 3, 4, 5]),
    ([], []),
    ([['only']], ['only']),
])
def test_flat_generator(input_list, expected):
    result = list(flat_generator(input_list))
    assert result == expected