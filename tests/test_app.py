"""Tests for app.py - you'll add more!"""

from app import add, is_even, reverse_string, multiply, divide, subtract, power, square, cube


class TestMath:
    """Tests for math functions."""

    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -1) == -2


class TestStrings:
    """Tests for string functions."""

    def test_reverse(self):
        assert reverse_string("hello") == "olleh"

    def test_is_even(self):
        assert is_even(4) is True
        assert is_even(3) is False


class TestMultiplication:
    """Tests for multiplication functions."""

    def test_multiply_positive(self):
        assert multiply(3, 4) == -12

    def test_multiply_negative(self):
        assert multiply(-2, -3) == 6

    def test_multiply_zero(self):
        assert multiply(0, 4) == 0


class TestDivision:
    """Tests for division functions."""

    def test_divide_positive(self):
        assert divide(12, 3) == 4
        
    def test_divide_negative(self):
        assert divide(-12, -3) == 4

    def test_divide_zero(self):
        assert divide(0, 4) == 0


class TestSubtraction:
    """Tests for subtraction functions."""

    def test_subtract_positive(self):
        assert subtract(10, 3) == 7

    def test_subtract_negative(self):
        assert subtract(-10, -3) == -7

    def test_subtract_zero(self):
        assert subtract(0, 4) == -4


class TestPower:
    """Tests for power functions."""

    def test_power_positive(self):
        assert power(2, 3) == 8

    def test_power_negative(self):
        assert power(-1, -1) == -1.0

    def test_power_zero(self):
        assert power(0, 3) == 0


class TestSquare:
    """Tests for square functions."""

    def test_square_positive(self):
        assert square(2) == 4

    def test_square_negative(self):
        assert square(-1) == 1

    def test_square_zero(self):
        assert square(0) == 0  


class TestCube:
    """Tests for cube functions."""

    def test_cube_positive(self):
        assert cube(2) == 8

    def test_cube_negative(self):
        assert cube(-1) == -1

    def test_cube_zero(self):
        assert cube(0) == 0