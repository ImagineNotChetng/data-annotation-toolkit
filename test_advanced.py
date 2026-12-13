import unittest
from advanced import inspect_yolo,inspect_cvat
class AdvancedTests(unittest.TestCase):
    def test_yolo(self):
        r=inspect_yolo("0 .5 .5 .2 .2\n0 .5 .5 .2 .2\nbad")
        self.assertEqual((r["valid"],r["invalid"],r["duplicates"]),(2,1,1))
    def test_xml(self):
        r=inspect_cvat('<annotations><image width="10" height="10"><box label="a" xtl="1" ytl="1" xbr="11" ybr="5"/></image></annotations>')
        self.assertEqual(r["invalid"],1)
