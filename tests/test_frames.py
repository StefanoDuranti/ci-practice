import pytest

from ministats.core import moving_average
from ministats.frames import rolling_mean


def test_rolling_mean_matches_moving_average():
    values = [1, 2, 3, 4, 5]
    assert rolling_mean(values, window=2) == pytest.approx(moving_average(values, window=2))
