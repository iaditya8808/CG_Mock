import pytest
from utils import calculate_average


# Fixture
@pytest.fixture
def sample_scores():
    return [80, 90, 100]


# Test case
def test_calculate_average(sample_scores):
    result = calculate_average(sample_scores)

    assert result == 90