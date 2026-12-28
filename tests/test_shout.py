import unittest

from shout import shout


class ShoutTest(unittest.TestCase):
    def test_shouts_greeting_in_upper_case_with_exclamation_mark(self):
        self.assertEqual(shout("Sam"), "HELLO, SAM!")
