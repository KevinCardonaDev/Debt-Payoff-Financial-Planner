from decimal import Decimal, ROUND_HALF_UP
from src.debt import Debt

def calculate_monthly_interest(debt: Debt) -> Decimal:
    annual_interest_rate = debt.interest_rate / 100
    monthly_interest_rate = annual_interest_rate / 12
    monthly_interest_payment = debt.balance * monthly_interest_rate
    return monthly_interest_payment.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)