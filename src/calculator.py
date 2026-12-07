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

def calculate_payoff_months(debt: Debt) -> int:
    temp_debt = Debt(debt.name, debt.balance, debt.interest_rate, debt.monthly_payment)
    payoff_months = 0

    if temp_debt.balance == 0:
        return 0

    elif temp_debt.monthly_payment <= calculate_monthly_interest(temp_debt):
        raise ValueError("This monthly payment will never pay off this debt")
    
    while temp_debt.balance > 0:
        temp_debt.balance = calculate_remaining_balance(temp_debt)
        payoff_months += 1
   
    return payoff_months

def calculate_total_interest(debt: Debt) -> Decimal:
    temp_debt = Debt(debt.name, debt.balance, debt.interest_rate, debt.monthly_payment)
    interest_accumulation = Decimal("0.00")

    if temp_debt.balance == 0:
        return Decimal("0.00")

    elif temp_debt.monthly_payment <= calculate_monthly_interest(temp_debt):
        raise ValueError("This monthly payment will never pay off this debt")

    while temp_debt.balance > 0:
        interest_accumulation += calculate_monthly_interest(temp_debt)
        temp_debt.balance = calculate_remaining_balance(temp_debt)
            
    return interest_accumulation

def generate_amortization_schedule(debt: Debt) -> list:
    temp_debt = Debt(debt.name, debt.balance, debt.interest_rate, debt.monthly_payment)
    month = 1
    payments_schedule = []

    if temp_debt.balance == 0:
        return payments_schedule

    elif temp_debt.monthly_payment <= calculate_monthly_interest(temp_debt):
        raise ValueError("This monthly payment will never pay off this debt")

    else:
        while temp_debt.balance > 0:
            starting_balance = temp_debt.balance
            interest_payment = calculate_monthly_interest(temp_debt)
            actual_payment = min(temp_debt.monthly_payment, temp_debt.balance + interest_payment)
            principal_payment = actual_payment - interest_payment
            remaining_balance = calculate_remaining_balance(temp_debt)
            monthly_record = {
                "month": month,
                "starting_balance": starting_balance,
                "monthly_payment": actual_payment,
                "interest_payment": interest_payment,
                "principal_payment": principal_payment,
                "remaining_balance": remaining_balance,
            }
            payments_schedule.append(monthly_record)
            temp_debt.balance = remaining_balance
            month += 1
        return payments_schedule