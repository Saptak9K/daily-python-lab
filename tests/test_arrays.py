import pytest

from arrays.max_subarray import max_subarray
from arrays.two_sum import two_sum


def test_two_sum_basic():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)


def test_two_sum_duplicates():
    assert two_sum([3, 3], 6) == (0, 1)


def test_two_sum_negative():
    assert two_sum([-3, 4, 3, 90], 0) == (0, 2)


def test_two_sum_no_solution():
    with pytest.raises(ValueError):
        two_sum([1, 2], 10)


def test_max_subarray_mixed():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_max_subarray_all_negative():
    assert max_subarray([-3, -1, -2]) == -1


def test_max_subarray_single():
    assert max_subarray([5]) == 5


def test_max_subarray_empty():
    with pytest.raises(ValueError):
        max_subarray([])
