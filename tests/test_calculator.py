from decimal import Decimal
from src.debt import Debt
from src.calculator import calculate_monthly_interest

debt1 = Debt("Auto Loan", 10000, 12, 222.44)
debt2 = Debt("Auto Loan", 5000, 6, 200)
debt3 = Debt("Auto Loan", 1000, 5, 100)
debt4 = Debt("Auto Loan", 10000, 0, 500)
debt5 = Debt("Auto Loan", 0, 12, 0)




assert calculate_monthly_interest(debt1) == Decimal("100.00")
print("Test 1 passed!")

assert calculate_monthly_interest(debt2) == Decimal("25.00")
print("Test 2 passed!")

assert calculate_monthly_interest(debt3) == Decimal("4.17")
print("Test 3 passed!")

assert calculate_monthly_interest(debt4) == Decimal("0.00")
print("Test 4 passed!")

assert calculate_monthly_interest(debt5) == Decimal("0.00")
print("Test 5 passed!")