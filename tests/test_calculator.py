from decimal import Decimal
from src.debt import Debt
from src.calculator import calculate_monthly_interest, calculate_principal_payment, calculate_remaining_balance

#------------------------ Debts ------------------------#

debt1 = Debt("Auto Loan", 10000, 12, 222.44)
debt2 = Debt("Auto Loan", 5000, 6, 200)
debt3 = Debt("Auto Loan", 1000, 5, 100)
debt4 = Debt("Auto Loan", 10000, 0, 500)
debt5 = Debt("Auto Loan", 0, 12, 0)
debt6 = Debt("Auto Loan", 250000, 6.25, 4862.32)

debt7 = Debt("Auto Loan", 100, 0, 150)
debt8 = Debt("Auto Loan", 10000, 12, 100)


#------------------------ Calculate Montly Interest Testing ------------------------#

print("#------------------------ Calculate Montly Interest Testing ------------------------#\n")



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
assert calculate_monthly_interest(debt6) == Decimal("1302.08")
print("Test 6 passed!\n")

#------------------------ Calculate Principal Payment Testing ------------------------#

print("#------------------------ Calculate Principal Payment Testing ------------------------#\n")

assert calculate_principal_payment(debt1) == Decimal("122.44")
print("Test 7 passed!")
assert calculate_principal_payment(debt2) == Decimal("175.00")
print("Test 8 passed!")
assert calculate_principal_payment(debt3) == Decimal("95.83")
print("Test 9 passed!")
assert calculate_principal_payment(debt4) == Decimal("500.00")
print("Test 10 passed!")
assert calculate_principal_payment(debt5) == Decimal("0.00")
print("Test 11 passed!")
assert calculate_principal_payment(debt6) == Decimal("3560.24")
print("Test 12 passed!\n")

#------------------------ Calculate Remaining Balance Testing ------------------------#

print("#------------------------ Calculate Remaining Balance Testing ------------------------#\n")

assert calculate_remaining_balance(debt1) == Decimal("9877.56")
print("Test 13 passed!")
assert calculate_remaining_balance(debt2) == Decimal("4825.00")
print("Test 14 passed!")
assert calculate_remaining_balance(debt3) == Decimal("904.17")
print("Test 15 passed!")
assert calculate_remaining_balance(debt4) == Decimal("9500.00")
print("Test 16 passed!")
assert calculate_remaining_balance(debt5) == Decimal("0.00")
print("Test 17 passed!")
assert calculate_remaining_balance(debt6) == Decimal("246439.76")
print("Test 18 passed!\n")

#------------------------ Edge Case Testing  ------------------------#

print("#------------------------ Edge Case Testing ------------------------#\n")

assert calculate_remaining_balance(debt7) == Decimal("0.00")
print("Test 19 passed!")
assert debt1.balance == Decimal("10000.00")
print("Test 20 passed!")
assert calculate_principal_payment(debt8) == Decimal("0.00")
print("Test 21 passed!\n")