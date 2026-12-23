from decimal import Decimal


def order_status(total_sar):
    """Check the food subtotal after a change, excluding delivery."""
    if type(total_sar) not in (int, float, Decimal) or not Decimal(str(total_sar)).is_finite() or total_sar < 0:
        raise ValueError("Enter a non-negative food total.")
    return "ready" if (round(total_sar, 12) if isinstance(total_sar, float) else total_sar) >= 100 else "on_hold"


def can_create(people, total_sar):
    if type(people) is not int or not 2 <= people <= 6:
        return False
    try:
        return order_status(total_sar) == "ready"
    except ValueError:
        return False
