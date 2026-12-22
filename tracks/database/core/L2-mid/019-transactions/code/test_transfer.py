import sqlite3
import unittest

from transfer import balances, open_bank, transfer


class TransferTest(unittest.TestCase):
    def setUp(self):
        self.bank = open_bank()
        self.addCleanup(self.bank.close)

    def test_moves_money(self):
        transfer(self.bank, 1, 2, 200)
        self.assertEqual(balances(self.bank), [300, 300])

    def test_not_enough_money_changes_nothing(self):
        with self.assertRaises(sqlite3.IntegrityError):
            transfer(self.bank, 1, 2, 501)
        self.assertEqual(balances(self.bank), [500, 100])

    def test_unknown_account_changes_nothing(self):
        for from_id, to_id in ((1, 99), (99, 2)):
            with self.assertRaises(LookupError):
                transfer(self.bank, from_id, to_id, 50)
            self.assertEqual(balances(self.bank), [500, 100])

    def test_rejects_non_positive_amount(self):
        with self.assertRaises(ValueError):
            transfer(self.bank, 1, 2, -50)
        self.assertEqual(balances(self.bank), [500, 100])


if __name__ == "__main__":
    unittest.main()
