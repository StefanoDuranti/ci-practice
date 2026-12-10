import pytest

from ministats.core import mean, median, moving_average, variance

def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_of_empty_list_raises():
    with pytest.raises(ValueError):
        mean([])


def test_median_odd_length():
    assert median([3, 1, 2]) == 2


def test_median_even_length():
    assert median([4, 1, 3, 2]) == 2.5


def test_moving_average():
    assert moving_average([1, 2, 3, 4, 5], window=2) == [1.5, 2.5, 3.5, 4.5]

def test_variance():
    # population variance: divide by n, not n - 1
    assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0
