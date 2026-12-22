from decimal import Decimal


def shares(fee, people):
    """Split evenly, assigning leftover halalas one at a time."""
    cents = Decimal(str(fee)) * 100
    if not cents.is_finite() or cents < 0 or cents != int(cents):
        raise ValueError("Invalid fee")
    if type(people) is not int or not 2 <= people <= 6:
        raise ValueError("Use 2 to 6 people")
    base, extra = divmod(int(cents), people)
    return [Decimal(base + (i < extra)) / 100 for i in range(people)]
