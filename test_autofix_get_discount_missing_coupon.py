from app.orders import get_discount


def test_get_discount_missing_coupon():
    # Original bug: order without a "coupon" key raised AttributeError on None.upper()
    assert get_discount({}) == ""
    # Explicit null coupon should also be handled gracefully
    assert get_discount({"coupon": None}) == ""
    # Valid coupon behavior must be preserved
    assert get_discount({"coupon": "save10"}) == "SAVE10"
