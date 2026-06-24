"""Logica ordini — contiene un bug intenzionale per la demo AutoFix."""


def get_discount(order: dict) -> str:
    coupon = order.get("coupon") or ""
    return coupon.upper()


def calculate_total(items: list[dict]) -> float:
    total = 0.0
    for item in items:
        total += item["price"] * item["qty"]
    return round(total, 2)
