from decimal import Decimal 

class Debt:
    def __init__(self, name, balance, interest_rate, monthly_payment):
        self.name: str = name
        self.balance: Decimal = Decimal(str(balance))
        self.interest_rate: Decimal = Decimal(str(interest_rate))
        self.monthly_payment: Decimal = Decimal(str(monthly_payment))

    def __str__(self) -> str:
        return (
            f"Debt Name: {self.name}\n"
            f"Outstanding Balance: ${self.balance:,.2f}\n"
            f"Annual Interest Rate: {self.interest_rate:,.2f}%\n"
            f"Monthly Payment: ${self.monthly_payment:,.2f}"
        )