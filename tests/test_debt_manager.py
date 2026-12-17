import pytest
from decimal import Decimal
from src.debt import Debt
from src.debt_manager import DebtManager


#Initialize DebtManager
def test_initialize_debt_manager():
    manager = DebtManager()

    assert manager.get_debts() == []


#Add Single Debt
def test_add_single_debt():
    manager = DebtManager()
    debt = Debt("Auto Loan", 25000, 5.29, 650)

    manager.add_debt(debt)

    assert len(manager.get_debts()) == 1
    assert manager.get_debts()[0] is debt


#Add Multiple Debts
def test_add_multiple_debts():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)
    debt3 = Debt("Personal Loan", 10000, 8, 300)

    manager.add_debt(debt1)
    manager.add_debt(debt2)
    manager.add_debt(debt3)

    assert len(manager.get_debts()) == 3
    assert manager.get_debts() == [debt1, debt2, debt3]


#Add Invalid Debt Object
def test_add_invalid_debt():
    manager = DebtManager()

    with pytest.raises(TypeError, match="Only Debt objects can be added"):
        manager.add_debt("Auto Loan")

    assert manager.get_debts() == []


#Add Debts With Identical Names
def test_add_debts_with_identical_names():
    manager = DebtManager()
    debt1 = Debt("Credit Card", 5000, 24, 200)
    debt2 = Debt("Credit Card", 7500, 18, 250)

    manager.add_debt(debt1)
    manager.add_debt(debt2)

    assert len(manager.get_debts()) == 2
    assert manager.get_debts() == [debt1, debt2]


#Remove Existing Debt
def test_remove_existing_debt():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)

    manager.add_debt(debt1)
    manager.add_debt(debt2)
    manager.remove_debt(debt1)

    assert len(manager.get_debts()) == 1
    assert debt1 not in manager.get_debts()
    assert debt2 in manager.get_debts()


#Remove Nonexistent Debt
def test_remove_nonexistent_debt():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)

    manager.add_debt(debt1)

    with pytest.raises(ValueError, match="Debt not found"):
        manager.remove_debt(debt2)

    assert manager.get_debts() == [debt1]


#Remove Invalid Debt Object
def test_remove_invalid_debt():
    manager = DebtManager()
    debt = Debt("Auto Loan", 25000, 5.29, 650)

    manager.add_debt(debt)

    with pytest.raises(TypeError, match="Only Debt objects can be removed"):
        manager.remove_debt("Auto Loan")

    assert manager.get_debts() == [debt]


#Remove Debt From Empty Collection
def test_remove_debt_from_empty_collection():
    manager = DebtManager()
    debt = Debt("Auto Loan", 25000, 5.29, 650)

    with pytest.raises(ValueError, match="Debt not found"):
        manager.remove_debt(debt)

    assert manager.get_debts() == []


#Calculate Single Debt Balance
def test_calculate_single_debt_balance():
    manager = DebtManager()
    debt = Debt("Auto Loan", 25000, 5.29, 650)

    manager.add_debt(debt)

    result = manager.calculate_total_balance()

    assert isinstance(result, Decimal)
    assert result == Decimal("25000.00")


#Calculate Multiple Debt Balances
def test_calculate_multiple_debt_balances():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)
    debt3 = Debt("Personal Loan", 10000, 8, 300)

    manager.add_debt(debt1)
    manager.add_debt(debt2)
    manager.add_debt(debt3)

    assert manager.calculate_total_balance() == Decimal("42500.00")


#Calculate Empty Collection Balance
def test_calculate_empty_collection_balance():
    manager = DebtManager()

    result = manager.calculate_total_balance()

    assert isinstance(result, Decimal)
    assert result == Decimal("0.00")


#Calculate Debt Balances With Cents
def test_calculate_debt_balances_with_cents():
    manager = DebtManager()
    debt1 = Debt("Credit Card", "100.55", 12, 50)
    debt2 = Debt("Personal Loan", "200.25", 8, 100)

    manager.add_debt(debt1)
    manager.add_debt(debt2)

    assert manager.calculate_total_balance() == Decimal("300.80")


#Calculate Single Monthly Payment
def test_calculate_single_monthly_payment():
    manager = DebtManager()
    debt = Debt("Auto Loan", 25000, 5.29, 650)

    manager.add_debt(debt)

    result = manager.calculate_total_monthly_payments()

    assert isinstance(result, Decimal)
    assert result == Decimal("650.00")


#Calculate Multiple Monthly Payments
def test_calculate_multiple_monthly_payments():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)
    debt3 = Debt("Personal Loan", 10000, 8, 300)

    manager.add_debt(debt1)
    manager.add_debt(debt2)
    manager.add_debt(debt3)

    assert manager.calculate_total_monthly_payments() == Decimal("1200.00")


#Calculate Empty Collection Monthly Payments
def test_calculate_empty_collection_monthly_payments():
    manager = DebtManager()

    result = manager.calculate_total_monthly_payments()

    assert isinstance(result, Decimal)
    assert result == Decimal("0.00")


#Retrieve Stored Debts
def test_retrieve_stored_debts():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)

    manager.add_debt(debt1)
    manager.add_debt(debt2)

    result = manager.get_debts()

    assert isinstance(result, list)
    assert result == [debt1, debt2]
    assert result[0] is debt1
    assert result[1] is debt2


#Retrieve Empty Collection
def test_retrieve_empty_collection():
    manager = DebtManager()

    result = manager.get_debts()

    assert isinstance(result, list)
    assert result == []


#Modify Returned Debt Collection
def test_modify_returned_debt_collection():
    manager = DebtManager()
    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)
    debt3 = Debt("Personal Loan", 10000, 8, 300)

    manager.add_debt(debt1)
    manager.add_debt(debt2)

    duplicate = manager.get_debts()
    duplicate.remove(debt1)
    duplicate.append(debt3)

    assert duplicate == [debt2, debt3]
    assert manager.get_debts() == [debt1, debt2]
    assert manager.get_debts() is not manager.get_debts()


#Independent DebtManager Instances
def test_independent_debt_manager_instances():
    manager1 = DebtManager()
    manager2 = DebtManager()

    debt1 = Debt("Auto Loan", 25000, 5.29, 650)
    debt2 = Debt("Credit Card", 7500, 24, 250)

    manager1.add_debt(debt1)
    manager2.add_debt(debt2)

    assert manager1.get_debts() == [debt1]
    assert manager2.get_debts() == [debt2]

    manager1.remove_debt(debt1)

    assert manager1.get_debts() == []
    assert manager2.get_debts() == [debt2]