import pytest

from src.activity_detector import detect_activity


@pytest.mark.parametrize(
    "speed, expected",
    [
        (-1, "INVALID"),
        (0, "STANDING"),
        (3, "WALKING"),
        (4, "RUNNING"),
        (8, "RUNNING"),
        (12, "BIKING"),
        (float("nan"), "INVALID"),
        (float("inf"), "INVALID"),
    ],
)
def test_detect_activity(speed, expected):
    assert detect_activity(speed) == expected