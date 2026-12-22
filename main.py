from decimal import Decimal, InvalidOperation
from delivery import shares
from rules import can_create, order_status


def money(value):
    amount = Decimal(value)
    if not amount.is_finite() or amount < 0 or amount > 999999 or amount != amount.quantize(Decimal("0.01")):
        raise ValueError
    return amount


def main():
    items = [money(v) for v in input("Food cost per person in SAR (e.g. 50 40 30): ").split()]
    if not can_create(len(items), sum(items)):
        print("Rejected. Use 2 to 6 people and at least SAR 100 before delivery.")
        return
    fee = money(input("Delivery fee in SAR: "))
    while True:
        total = sum(items)
        print(f"Food: SAR {total:.2f}")
        if len(items) < 2:
            print("On hold. At least two people are required.")
            return
        print(order_status(total))
        if not can_create(len(items), total):
            print(f"Add SAR {100-total:.2f} to reach the minimum.")
            print("Estimated delivery per member (SAR):", *(f"{x:.2f}" for x in shares(fee, len(items))))
            return
        for i, part in enumerate(shares(fee, len(items)), 1):
            print(f"Member {i}: delivery SAR {part:.2f}")
        answer = input("Which member left? Enter the current number or press Enter to finish: ")
        if not answer:
            return
        if not 1 <= int(answer) <= len(items):
            raise ValueError
        items.pop(int(answer)-1)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, InvalidOperation):
        print("Check the member number or enter a non-negative SAR amount with up to two decimal places.")
