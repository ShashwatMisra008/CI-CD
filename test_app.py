import pytest
from app import calculate_bill, calculate_final_price, check_customer, discounted_price


def test_calculate_bill():
    assert calculate_bill(10, 2) == 20
    assert calculate_bill(5, 5) == 25
    assert calculate_bill(0, 10) == 0


def test_check_customer():
    assert check_customer(20) == "Eligible"
    assert check_customer(17) == "Not Eligible"
    assert check_customer(18) == "Eligible"
    assert check_customer(60) == "Eligible"


def test_discounted_price():
    assert discounted_price(100, 20) == 80
    assert discounted_price(200, 0) == 200


def test_calculate_final_price():
    assert calculate_final_price(100, 61) == 80
    assert calculate_final_price(100, 60) == 100
    assert calculate_final_price(250, 70) == 200


def test_negative_inputs_raise_error():
    with pytest.raises(ValueError):
        calculate_bill(-10, 2)
    with pytest.raises(ValueError):
        check_customer(-1)
    with pytest.raises(ValueError):
        calculate_final_price(100, -5)