import pytest
from app.validators import is_valid_time, is_valid_date


class TestValidDate:
    def test_correct_date(self):
        assert is_valid_date("01.01") is True

    def test_last_day_of_year(self):
        assert is_valid_date("31.12") is True

    def test_wrong_format_no_dot(self):
        assert is_valid_date("0101") is False

    def test_wrong_format_slash(self):
        assert is_valid_date("01/01") is False

    def test_invalid_month_zero(self):
        assert is_valid_date("01.00") is False

    def test_invalid_day_zero(self):
        assert is_valid_date("00.01") is False

    def test_invalid_month_13(self):
        assert is_valid_date("01.13") is False

    def test_invalid_day_32(self):
        assert is_valid_date("32.01") is False

    def test_empty_str(self):
        assert is_valid_date("") is False

    def test_wrong_str(self):
        assert is_valid_date("nums") is False


class TestValidTime:
    def test_correct_time(self):
        assert is_valid_time("12:00") is True

    def test_midnight(self):
        assert is_valid_time("00:00") is True

    def test_end_of_day(self):
        assert is_valid_time("23:59") is True

    def test_wrong_format_dot(self):
        assert is_valid_time("10.00") is False

    def test_invalid_hours(self):
        assert is_valid_time("24:00") is False

    def test_invalid_minutes(self):
        assert is_valid_time("10:60") is False

    def test_empty_str(self):
        assert is_valid_time("") is False
