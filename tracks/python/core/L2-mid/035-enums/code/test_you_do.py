import unittest

from you_do import Channel, Permission, Weekday, can_edit


class YouDoTest(unittest.TestCase):
    def test_weekday(self):
        self.assertEqual([day.name for day in Weekday if day.is_weekend], ["SAT", "SUN"])
        self.assertIs(Weekday.SUN.next(), Weekday.MON)
        self.assertIs(Weekday.MON.next(), Weekday.TUE)

    def test_channel(self):
        self.assertIs(Channel.parse(" SMS "), Channel.SMS)
        with self.assertRaisesRegex(ValueError, "unknown channel 'fax', use one of: email, sms"):
            Channel.parse("fax")

    def test_permission(self):
        self.assertTrue(can_edit(Permission.READ | Permission.WRITE | Permission.DELETE))
        self.assertFalse(can_edit(Permission.READ))


if __name__ == "__main__":
    unittest.main()
