import unittest
from annotation_qc import inspect_yolo, inspect_cvat

class PublicAPITests(unittest.TestCase):
    def test_yolo(self):
        self.assertEqual(inspect_yolo("0 .5 .5 .2 .2")["valid"], 1)
    def test_cvat(self):
        self.assertEqual(inspect_cvat("<annotations/>")["invalid"], 0)
