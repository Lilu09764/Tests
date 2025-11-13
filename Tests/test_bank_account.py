import unittest
from main import BankAccount, InsufficientFunds


class TestBankAccount(unittest.TestCase):

    def test_initial_balance_default(self):
        account = BankAccount()
        self.assertEqual(account.get_balance(), 0)

    def test_initial_balance_custom(self):
        account = BankAccount(100.0)
        self.assertEqual(account.get_balance(), 100.0)

    def test_initial_balance_negative(self):
        account = BankAccount(-50.0)
        self.assertEqual(account.get_balance(), -50.0)

    # --- deposit ---
    def test_deposit_positive(self):
        account = BankAccount(100.0)
        account.deposit(50.0)
        self.assertEqual(account.get_balance(), 150.0)

    def test_deposit_zero(self):
        account = BankAccount(100.0)
        with self.assertRaises(ValueError):
            account.deposit(0)

    def test_deposit_negative(self):
        account = BankAccount(100.0)
        with self.assertRaises(ValueError):
            account.deposit(-10.0)

    def test_deposit_non_numeric(self):
        account = BankAccount(100.0)
        with self.assertRaises(TypeError):
            account.deposit("100")

    # --- withdraw ---
    def test_withdraw_positive(self):
        account = BankAccount(100.0)
        account.withdraw(30.0)
        self.assertEqual(account.get_balance(), 70.0)

    def test_withdraw_exact_balance(self):
        account = BankAccount(50.0)
        account.withdraw(50.0)
        self.assertEqual(account.get_balance(), 0.0)

    def test_withdraw_zero(self):
        account = BankAccount(100.0)
        with self.assertRaises(ValueError):
            account.withdraw(0)

    def test_withdraw_negative(self):
        account = BankAccount(100.0)
        with self.assertRaises(ValueError):
            account.withdraw(-10.0)

    def test_withdraw_insufficient_funds(self):
        account = BankAccount(20.0)
        with self.assertRaises(InsufficientFunds):
            account.withdraw(30.0)

    def test_withdraw_non_numeric(self):
        account = BankAccount(100.0)
        with self.assertRaises(TypeError):
            account.withdraw("20")

    # --- get_balance ---
    def test_get_balance_after_operations(self):
        account = BankAccount(100.0)
        account.deposit(25.0)
        account.withdraw(10.0)
        self.assertEqual(account.get_balance(), 115.0)

    # --- transfer ---
    def test_transfer_success(self):
        acc1 = BankAccount(100.0)
        acc2 = BankAccount(0.0)
        acc1.transfer(acc2, 30.0)
        self.assertEqual(acc1.get_balance(), 70.0)
        self.assertEqual(acc2.get_balance(), 30.0)

    def test_transfer_zero(self):
        acc1 = BankAccount(100.0)
        acc2 = BankAccount(0.0)
        with self.assertRaises(ValueError):
            acc1.transfer(acc2, 0)

    def test_transfer_negative(self):
        acc1 = BankAccount(100.0)
        acc2 = BankAccount(0.0)
        with self.assertRaises(ValueError):
            acc1.transfer(acc2, -10.0)

    def test_transfer_insufficient_funds(self):
        acc1 = BankAccount(10.0)
        acc2 = BankAccount(0.0)
        with self.assertRaises(InsufficientFunds):
            acc1.transfer(acc2, 20.0)

    def test_transfer_to_non_account(self):
        acc1 = BankAccount(100.0)
        with self.assertRaises(TypeError):
            acc1.transfer("not an account", 10.0)

    def test_transfer_non_numeric_amount(self):
        acc1 = BankAccount(100.0)
        acc2 = BankAccount(0.0)
        with self.assertRaises(TypeError):
            acc1.transfer(acc2, "10")


if __name__ == '__main__':
    unittest.main()