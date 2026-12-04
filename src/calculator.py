from decimal import Decimal, ROUND_HALF_UP
from src.debt import Debt

def calculate_monthly_interest(debt: Debt) -> Decimal:
    annual_interest_rate = debt.interest_rate / 100
    monthly_interest_rate = annual_interest_rate / 12
    monthly_interest_payment = debt.balance * monthly_interest_rate
    return monthly_interest_payment.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def calculate_principal_payment(debt: Debt) -> Decimal:
    monthly_interest = calculate_monthly_interest(debt)
    principal_payment = debt.monthly_payment - monthly_interest
    return principal_payment.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def calculate_remaining_balance(debt: Debt) -> Decimal:
    current_balance = debt.balance
    remaining_balance = max(current_balance - calculate_principal_payment(debt), Decimal("0.00"))
    return remaining_balance.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)