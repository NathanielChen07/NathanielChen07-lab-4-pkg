import pytest

from geometry import square, circle, area_stats

def test_square_area_zero_and_pos():
    side1 = 5
    side2 = 0
    assert square(side1).area() == 25
    assert square(side2).area() == 0

def test_circle():
    radius1 = 3
    radius2 = 0
    assert circle(radius1).area() == pytest.approx(28.27, abs = 0.1)
    assert circle(radius2).area() == 0

def test_stats_keys_values():
    square1 = square(3)
    circle1 = circle(2)
    square2 = square(5)
    list = [square1, circle1, square2]
    stats = area_stats(*list)
    assert isinstance(stats, dict)
    assert set(stats.keys()) == {"n", "total", "mean", "min", "max"}
    assert isinstance(stats["mean"], float)

def empty():
     with pytest.raises(ValueError):
        area_stats()