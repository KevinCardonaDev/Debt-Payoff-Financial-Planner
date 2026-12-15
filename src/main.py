from src.debt import Debt
from decimal import Decimal
import pandas as pd
from src.calculator import generate_amortization_schedule



print('============================================================')
print("             DEBTFREE - DEBT PAYOFF PLANNER"                 )
print('============================================================')

while True:
    try:
        debt_name = input("Please enter debt name: ")
        debt_balance = input("Please enter balance owed: ")
        debt_interest_rate = input("Please enter annual interest rate (%): ")
        debt_monthly_payment = input("Please enter your monthly payment: ")
        debt = Debt(debt_name, debt_balance, debt_interest_rate, debt_monthly_payment)
        break
    except (ValueError, TypeError) as error:
        print(f"\nERROR: {error}")
        print("Please correct the invalid information and try again.\n")



while True:
    try:
        table_data = generate_amortization_schedule(debt)
        break
    except (ValueError, TypeError) as error:
        print(f"\nERROR: {error}")
        print("Please correct your monthly payment and try again.\n")

        while True:
            try:
                debt_monthly_payment = input("Please enter a valid monthly payment: ")
                debt = Debt(debt_name, debt_balance, debt_interest_rate, debt_monthly_payment)
                break
            except (ValueError, TypeError) as error:
                print(f"\nERROR: {error}")

print("\nDEBT INFORMATION:\n")  
print(debt)
total_interest = sum((row["interest_payment"] for row in table_data), Decimal("0.00"))

print("------------------------------------------------------------")
print("\nFIRST MONTH BREAKDOWN:\n")

if table_data:
    first_month = table_data[0]
    print(f"Interest Payment: ${first_month['interest_payment']:,.2f}")
    print(f"Principal Payment: ${first_month['principal_payment']:,.2f}")
    print(f"Remaining Balance: ${first_month['remaining_balance']:,.2f}")
else:   
    print("Interest Payment: $0.00")
    print("Principal Payment: $0.00")
    print("Remaining Balance: $0.00")


print("------------------------------------------------------------")

print("\nPAYOFF PROJECTION:\n")

payoff_months = len(table_data)
month_label = "month" if payoff_months == 1 else "months"

print(f"Months Until Payoff: {payoff_months} {month_label}")
print(f"Total Principal: ${debt.balance:,.2f}")
print(f"Total Interest: ${total_interest:,.2f}")
print(f"Total Amount Paid: ${total_interest + debt.balance:,.2f}")
print("------------------------------------------------------------")
print("\nAMORTIZATION SCHEDULE:\n")




if not table_data:
    print("No payments required. Debt is already paid off.")
else:
    table_df = pd.DataFrame(table_data)
    table_df.columns = ["Month", "Balance", "Payment", "Interest", "Principal", "Remaining"]

    monetary_columns = ["Balance", "Payment", "Interest", "Principal", "Remaining"]
    for column in monetary_columns:
        table_df[column] = table_df[column].map(lambda x: f"${x:,.2f}")
    print(table_df.to_string(index=False))

print("------------------------------------------------------------")
print(f"TOTAL:         ${total_interest + debt.balance:,.2f}  ${total_interest:,.2f}  ${debt.balance:,.2f}")
print('============================================================')
print("                   DEBT FULLY PAID OFF"                      )
print('============================================================')