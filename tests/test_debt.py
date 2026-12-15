import pytest
from decimal import Decimal
from src.debt import Debt

def test_valid_debt_creation():
    debt = Debt("Auto Loan", 10000, 6.25, 300)

    assert debt.name == "Auto Loan"
    assert debt.balance == Decimal("10000")
    assert debt.interest_rate == Decimal("6.25")
    assert debt.monthly_payment == Decimal("300")

#Empty Debt Name
def test_empty_debt_name():
    with pytest.raises(ValueError, match="Debt name cannot be empty."):
        Debt("", 10000, 6.25, 300)

#White Space on debt name
def test_whitespace_debt_name():
    with pytest.raises(ValueError, match="Debt name cannot be empty."):
        Debt("   ", 10000, 6.25, 300)

#Numeric Debt Name
def test_numeric_debt_name():
    with pytest.raises(TypeError, match="Debt name must be a string."):
        Debt(123, 10000, 6.25, 300)

#Negative Balance
def test_negative_balance():
    with pytest.raises(ValueError, match="Balance cannot be negative"):
        Debt("Auto Loan", -10000, 6.25, 300)

#Negative Interest Rate
def test_negative_interest_rate():
    with pytest.raises(ValueError, match="Interest rate cannot be negative"):
        Debt("Auto Loan", 10000, -6.25, 300)

#Balance Paid Off
def test_zero_balance():
    debt = Debt("Auto Loan", 0, 6.25, 300)
    assert debt.name == "Auto Loan"
    assert debt.balance == Decimal("0")
    assert debt.interest_rate == Decimal("6.25")
    assert debt.monthly_payment == Decimal("300")

#Negative Monthly Payment
def test_negative_monthly_payment():
    with pytest.raises(ValueError, match="Monthly payment cannot be negative"):
        Debt("Auto Loan", 10000, 6.25, -300)

#Zero Interest Rate
def test_zero_interest_rate():
    debt = Debt("Auto Loan", 10000, 0, 300)
    assert debt.interest_rate == Decimal("0")

#Zero Monthly Payment
def test_zero_monthly_payment():
    debt = Debt("Auto Loan", 10000, 6.25, 0)
    assert debt.monthly_payment == Decimal("0")

#Invalid Numeric String
def test_invalid_numeric_string():
    with pytest.raises(ValueError, match="Balance must be a number"):
        Debt("Auto Loan", "abc", 6.25, 300)

#NaN Balance
def test_nan_balance():
    with pytest.raises(ValueError, match="Balance must be a finite number"):
        Debt("Auto Loan", "NaN", 6.25, 300)

#Infinite Balance
def test_infinite_balance():
    with pytest.raises(ValueError, match="Balance must be a finite number"):
        Debt("Auto Loan", "Infinity", 6.25, 300)

#Valid Numeric Strings
def test_valid_numeric_strings():
    debt = Debt("Auto Loan", "10000", "6.25", "300")
    assert debt.name == "Auto Loan"
    assert debt.balance == Decimal("10000")
    assert debt.interest_rate == Decimal("6.25")
    assert debt.monthly_payment == Decimal("300")

#Fractional Cent Balance
def test_fractional_cent_balance():
    with pytest.raises(ValueError, match="Balance cannot contain fractional cents"):
        Debt("Auto Loan", "100.555", "5", "50")

#Valid Decimal Balance
def test_valid_decimal_balance():
    debt = Debt("Auto Loan", "100.55", "5", "50")
    assert debt.balance == Decimal("100.55")

#Fractional Cent Monthly Payment
def test_fractional_cent_monthly_payment():
    with pytest.raises(ValueError, match="Monthly payment cannot contain fractional cents"):
        Debt("Auto Loan", "10000", "6.25", "0.001")

#Valid Decimal Monthly Payment
def test_valid_decimal_monthly_payment():
    debt = Debt("Auto Loan", "10000", "6.25", "50.25")
    assert debt.monthly_payment == Decimal("50.25")

#High Precision Interest Rate
def test_high_precision_interest_rate():
    debt = Debt("Auto Loan", "10000", "5.375", "300")
    assert debt.interest_rate == Decimal("5.375")

#Balance With Trailing Zeros
def test_balance_with_trailing_zeros():
    debt = Debt("Auto Loan", "100.000", "6.25", "50")
    assert debt.balance == Decimal("100.00")