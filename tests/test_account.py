import pytest
from oop_finance_cli.account import BankAccount

def test_deposit_adds_to_balance():
    acc = BankAccount("Kendrick", 100.0)
    acc.deposit(50.0)
    assert acc.balance == 150.0

def test_withdraw_subtracts_from_balance():
    acc = BankAccount("Kendrick", 100.0)
    acc.withdraw(40.0)
    assert acc.balance == 60.0

def test_negative_deposit_raises_erro():
    acc = BankAccount("Kendrick", 100.0)
    with pytest.raises(ValueError):
        acc.deposit(-10.0)

def test_overdraft_raise_error():
    acc = BankAccount("Kendrick", 100.0)
    with pytest.raises(ValueError):
        acc.withdraw(500.0)

