"""
Test suite for the Calculator class.
"""
from unittest import expectedFailure

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""
    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("a, b", [
        (1000001, 0),     # a above MAX_VALUE
        (0, 1000001),     # b above MAX_VALUE
        (-1000001, 0),    # a below MIN_VALUE
        (0, -1000001),    # b below MIN_VALUE
    ])
    def test_add_out_of_range_raises(self, a, b):
        """Test adding a number outside the valid range raises an exception."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 0, 1000000),     # exactly MAX_VALUE is valid
        (0, -1000000, -1000000),   # exactly MIN_VALUE is valid
        (1000000, -1000000, 0),
        (0, 1000000, 1000000),     # exactly MAX_VALUE as b is valid
        (-1000000, 0, -1000000),   # exactly MIN_VALUE as a is valid
    ])
    def test_add_boundary_values(self, a, b, expected):
        """Test adding values exactly on the range boundaries is allowed."""
        calc = Calculator()
        assert calc.add(a, b) == expected


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a= 7
        b = 3
        expected = 4
        result = calc.subtract(a, b)
        assert result == expected

    def test_subtract_invalid_numbers(self):
        """Test subtracting invalid numbers."""
        calc = Calculator()
        pos_max = 1000001
        neg_max = -1000001
        with pytest.raises(InvalidInputException):
            calc.subtract(pos_max, neg_max)

    @pytest.mark.parametrize("a, b", [
        (-1000001, 0),    # a below MIN_VALUE
        (0, -1000001),    # b below MIN_VALUE
    ])
    def test_subtract_below_min_raises(self, a, b):
        """Test subtracting a number below the minimum raises an exception."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 0, 1000000),     # exactly MAX_VALUE is valid
        (0, -1000000, 1000000),    # exactly MIN_VALUE is valid
        (-1000000, 0, -1000000),
        (0, 1000000, -1000000),    # exactly MAX_VALUE as b is valid
    ])
    def test_subtract_boundary_values(self, a, b, expected):
        """Test subtracting values exactly on the range boundaries is allowed."""
        calc = Calculator()
        assert calc.subtract(a, b) == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 0),    # a above MAX_VALUE alone
        (0, 1000001),    # b above MAX_VALUE alone
    ])
    def test_subtract_above_max_raises(self, a, b):
        """Test subtracting a number above the maximum raises an exception."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)




class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a = 7
        b = 3
        expected = 21
        result = calc.multiply(a, b)
        assert result == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 1),     # a above MAX_VALUE
        (1, 1000001),     # b above MAX_VALUE
        (-1000001, 1),    # a below MIN_VALUE
        (1, -1000001),    # b below MIN_VALUE
    ])
    def test_multiply_out_of_range_raises(self, a, b):
        """Test multiplying a number outside the valid range raises an exception."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 1, 1000000),     # exactly MAX_VALUE is valid
        (-1000000, 1, -1000000),   # exactly MIN_VALUE is valid
        (1, -1000000, -1000000),
        (1, 1000000, 1000000),     # exactly MAX_VALUE as b is valid
    ])
    def test_multiply_boundary_values(self, a, b, expected):
        """Test multiplying values exactly on the range boundaries is allowed."""
        calc = Calculator()
        assert calc.multiply(a, b) == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # TODO: Implement
        calc = Calculator()
        a = 10
        b = 2
        expected = 5
        result = calc.divide(a, b)
        assert result == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 1),     # a above MAX_VALUE
        (1, 1000001),     # b above MAX_VALUE
        (-1000001, 1),    # a below MIN_VALUE
        (1, -1000001),    # b below MIN_VALUE
    ])
    def test_divide_out_of_range_raises(self, a, b):
        """Test dividing with a number outside the valid range raises an exception."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)

    def test_divide_by_zero_raises(self):
        """Test dividing by zero raises a ValueError."""
        calc = Calculator()
        with pytest.raises(ValueError, match=r"^Cannot divide by zero$"):
            calc.divide(10, 0)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 1, 1000000),     # exactly MAX_VALUE is valid
        (-1000000, 1, -1000000),   # exactly MIN_VALUE is valid
        (1, -1000000, -0.000001),
        (1, 1000000, 0.000001),    # exactly MAX_VALUE as b is valid
    ])
    def test_divide_boundary_values(self, a, b, expected):
        """Test dividing values exactly on the range boundaries is allowed."""
        calc = Calculator()
        assert calc.divide(a, b) == pytest.approx(expected)


