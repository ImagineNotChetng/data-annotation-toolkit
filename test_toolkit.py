import unittest
from toolkit import valid
class TestLabels(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(valid("0 .5 .5 .2 .2"))
    def test_invalid(self):
        for line in ["0 .1 .5 .8 .2","-1 .5 .5 .2 .2","bad","0 .5 .5 nan .2"]:
            self.assertFalse(valid(line))
