import re

DATE_PATTERN = re.compile(r"^\d{2}\.\d{2}$")
TIME_PATTERN = re.compile(r"^\d{2}\.\d{2}$")


def is_valid_date(value: str) -> bool:
    if not DATE_PATTERN.match(value):
        return False
    day, month = int(value[:2]), int(value[3:])
    return 1 <= month <= 12 and 1 <= day <= 31


def is_valid_time(value: str) -> bool:
    if not TIME_PATTERN.match(value):
        return False
    hour, minute = int(value[:2]), int(value[3:])
    return 0 <= hour <= 23 and 0 <= minute <= 59
