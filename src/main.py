import sys
from src.debt import Debt
from decimal import Decimal
import pandas as pd
from src.calculator import generate_amortization_schedule



print('============================================================')
print("             DEBTFREE - DEBT PAYOFF PLANNER"                 )
print('============================================================')

print("\nDEBT INFORMATION:\n")

# print("Please insert Debt Name, Outstanding Balance, Interest Rate, Monthly Payment")

debt = Debt("Auto Loan", 49744.07, 5.29, 947)
# debt = Debt("Auto Loan", 42000.00, 5.90, 687)
print(debt)
try:
    table_data = generate_amortization_schedule(debt)
except ValueError as error:
    print(f"\nERROR: {error}")
    sys.exit(1)
    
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

print(f"Months Until Payoff: {len(table_data)} months")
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