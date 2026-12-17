from src.debt import Debt
from decimal import Decimal

class DebtManager():
    def __init__(self):
        self.debts: list[Debt] = []

    def add_debt(self, debt: Debt) -> None:
        if not isinstance(debt, Debt):
            raise TypeError("Only Debt objects can be added to the debt collection.")
        
        self.debts.append(debt)

    def remove_debt(self, debt: Debt) -> None:
        if not isinstance(debt, Debt):
            raise TypeError("Only Debt objects can be removed from the debt collection.")
        if debt not in self.debts:
            raise ValueError("Debt not found in the debt collection.")
        self.debts.remove(debt)

    def calculate_total_balance(self) -> Decimal:
        total = Decimal("0.00")
        for debt in self.debts:
            total += debt.balance
        return total

    def calculate_total_monthly_payments(self) -> Decimal:
        total = Decimal("0.00")
        for debt in self.debts:
            total += debt.monthly_payment
        return total

    def get_debts(self) -> list[Debt]:
        return  self.debts.copy()