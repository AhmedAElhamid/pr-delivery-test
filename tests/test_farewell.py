import unittest

from farewell import farewell


class FarewellTest(unittest.TestCase):
    def test_says_goodbye_by_name(self):
        self.assertEqual(farewell("Sam"), "Goodbye, Sam")
