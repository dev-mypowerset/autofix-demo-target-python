from app.orders import calculate_total, get_discount


def test_get_discount_normal():
    assert get_discount({"coupon": "save10"}) == "SAVE10"


def test_calculate_total():
    items = [{"price": 10.0, "qty": 2}, {"price": 5.5, "qty": 1}]
    assert calculate_total(items) == 25.5
