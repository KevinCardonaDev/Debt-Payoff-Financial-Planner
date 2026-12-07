from decimal import Decimal
from src.debt import Debt
from src.calculator import calculate_monthly_interest, calculate_principal_payment, calculate_remaining_balance, calculate_payoff_months, calculate_total_interest, generate_amortization_schedule
# from src.calculator import *

#------------------------ Debts ------------------------#

debt1 = Debt("Auto Loan", 10000, 12, 222.44)
debt2 = Debt("Auto Loan", 5000, 6, 200)
debt3 = Debt("Auto Loan", 1000, 5, 100)
debt4 = Debt("Auto Loan", 10000, 0, 500)
debt5 = Debt("Auto Loan", 0, 12, 0)
debt6 = Debt("Auto Loan", 250000, 6.25, 4862.32)

debt7 = Debt("Auto Loan", 100, 0, 150)
debt8 = Debt("Auto Loan", 10000, 12, 100)
debt9 = Debt("Credit Card", 10000, 25, 50)
debt10 = Debt("Credit Card", 10000, 12, 0)
debt11 = Debt("Personal Loan", 1000, 12, 300)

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

#------------------------ Calculate Payoff Months Testing ------------------------#

print("#------------------------ Calculate Payoff Months Testing ------------------------#\n")

assert calculate_payoff_months(debt1) == 61
print("Test 22 passed!")
assert calculate_payoff_months(debt3) == 11
print("Test 23 passed!")
assert calculate_payoff_months(debt5) == 0
print("Test 24 passed!")
assert calculate_payoff_months(debt6) == 60
print("Test 25 passed!")
assert calculate_payoff_months(debt7) == 1
print("Test 26 passed!")
assert calculate_payoff_months(debt4) == 20
print("Test 27 passed!")

try:
    calculate_payoff_months(debt8)
except ValueError:
    print("Test 28 passed!")
else: 
    raise AssertionError("Test 28 failed: Expected ValueError")

try:
    calculate_payoff_months(debt9)
except ValueError:
    print("Test 29 passed!")
else: 
    raise AssertionError("Test 29 failed: Expected ValueError")

try:
    calculate_payoff_months(debt10)
except ValueError:
    print("Test 30 passed!")
else: 
    raise AssertionError("Test 30 failed: Expected ValueError")

original_balance = debt1.balance
calculate_payoff_months(debt1)
assert debt1.balance == original_balance
print("Test 31 passed!\n")

#------------------------ Calculate Total Interest Testing ------------------------#

print("#------------------------ Calculate Total Interest Testing ------------------------#\n")

assert calculate_total_interest(debt1) == Decimal("3346.77")
print("Test 32 passed!")
assert calculate_total_interest(debt2) == Decimal("354.69")
print("Test 33 passed!")
assert calculate_total_interest(debt3) == Decimal("23.61")
print("Test 34 passed!")
assert calculate_total_interest(debt4) == Decimal("0.00")
print("Test 35 passed!")
assert calculate_total_interest(debt5) == Decimal("0.00")
print("Test 36 passed!")
assert calculate_total_interest(debt6) == Decimal("41738.92")
print("Test 37 passed!")
assert calculate_total_interest(debt7) == Decimal("0.00")
print("Test 38 passed!")

try:
    calculate_total_interest(debt8)
except ValueError:
    print("Test 39 passed!")
else:
    raise AssertionError("Test 39 failed: Expected ValueError")

try:
    calculate_total_interest(debt9)
except ValueError:
    print("Test 40 passed!")
else:
    raise AssertionError("Test 40 failed: Expected ValueError")

try:
    calculate_total_interest(debt10)
except ValueError:
    print("Test 41 passed!")
else:
    raise AssertionError("Test 41 failed: Expected ValueError")

original_balance = debt1.balance
calculate_total_interest(debt1)
assert debt1.balance == original_balance
print("Test 42 passed!")

assert isinstance(calculate_total_interest(debt5), Decimal)
print("Test 43 passed!\n")

#------------------------ Generate Amortization Schedule Testing ------------------------#

print("#------------------------ Generate Amortization Schedule Testing ------------------------#\n")

schedule_of_debt11 = generate_amortization_schedule(debt11)
assert len(schedule_of_debt11) == 4
print("Test 44 passed!")

assert schedule_of_debt11[0]["month"] == 1
assert schedule_of_debt11[0]["starting_balance"] == Decimal("1000.00")
assert schedule_of_debt11[0]["monthly_payment"] == Decimal("300.00")
assert schedule_of_debt11[0]["interest_payment"] == Decimal("10.00")
assert schedule_of_debt11[0]["principal_payment"] == Decimal("290.00")
assert schedule_of_debt11[0]["remaining_balance"] == Decimal("710.00")
print("Test 45 passed!")

assert schedule_of_debt11[-1]["month"] == len(schedule_of_debt11)
assert schedule_of_debt11[-1]["starting_balance"] == Decimal("121.27")
assert schedule_of_debt11[-1]["monthly_payment"] == Decimal("122.48")
assert schedule_of_debt11[-1]["interest_payment"] == Decimal("1.21")
assert schedule_of_debt11[-1]["principal_payment"] == Decimal("121.27")
assert schedule_of_debt11[-1]["remaining_balance"] == Decimal("0.00")
print("Test 46 passed!")

total_principal = Decimal("0.00")
total_interest = Decimal("0.00")

for record in schedule_of_debt11:
    total_principal += record["principal_payment"]
    total_interest += record["interest_payment"]
assert total_principal == debt11.balance
assert total_interest == Decimal("22.48")
print("Test 47 passed!")
print("Test 48 passed!")
assert total_interest == calculate_total_interest(debt11)
print("Test 49 passed!")
assert len(schedule_of_debt11) == calculate_payoff_months(debt11)
print("Test 50 passed!")
assert len(generate_amortization_schedule(debt5)) == 0
print("Test 51 passed!")

schedule_of_debt4 = generate_amortization_schedule(debt4)
assert len(schedule_of_debt4) == 20
for month in schedule_of_debt4:
    assert month["monthly_payment"] == Decimal("500.00")
    assert month["interest_payment"] == Decimal("0.00")
    assert month["principal_payment"] == Decimal("500.00")
assert schedule_of_debt4[-1]["remaining_balance"] == Decimal("0.00")
print("Test 52 passed!")

schedule_of_debt7 = generate_amortization_schedule(debt7)

assert len(schedule_of_debt7) == 1
assert schedule_of_debt7[0]["starting_balance"] == Decimal("100.00")
assert schedule_of_debt7[0]["monthly_payment"] == Decimal("100.00")
assert schedule_of_debt7[0]["interest_payment"] == Decimal("0.00")
assert schedule_of_debt7[0]["principal_payment"] == Decimal("100.00")
assert schedule_of_debt7[0]["remaining_balance"] == Decimal("0.00")
print("Test 53 passed!")

try:
    generate_amortization_schedule(debt8)
except ValueError:
    print("Test 54 passed!")
else:
    raise AssertionError("Test 54 failed: Expected ValueError")

try:
    generate_amortization_schedule(debt9)
except ValueError:
    print("Test 55 passed!")
else:
    raise AssertionError("Test 55 failed: Expected ValueError")

try:
    generate_amortization_schedule(debt10)
except ValueError:
    print("Test 56 passed!")
else:
    raise AssertionError("Test 56 failed: Expected ValueError")

original_balance = debt1.balance
original_name = debt1.name
original_interest_rate = debt1.interest_rate
original_monthly_payment = debt1.monthly_payment

generate_amortization_schedule(debt1)

assert debt1.balance == original_balance
assert debt1.name == original_name
assert debt1.interest_rate == original_interest_rate
assert debt1.monthly_payment == original_monthly_payment
print("Test 57 passed!\n")

print("All calculator tests passed successfully!")
