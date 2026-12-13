"""Smoke-test the Streamlit workspace and bundled synthetic fixtures."""

from pathlib import Path
from unittest import TestCase

from streamlit.testing.v1 import AppTest

APP = Path(__file__).with_name("app.py")


class DashboardTests(TestCase):
    def test_empty_and_yolo_sample(self):
        view = AppTest.from_file(str(APP), default_timeout=25).run()
        self.assertFalse(view.exception)
        self.assertTrue(any("Upload a label file" in node.value for node in view.info))
        view.checkbox[0].check().run()
        self.assertFalse(view.exception)
        by_label = {m.label: m.value for m in view.metric}
        self.assertEqual(by_label, {"Files checked": "1", "Invalid annotations": "1", "YOLO duplicates": "1"})

    def test_cvat_sample(self):
        view = AppTest.from_file(str(APP), default_timeout=25).run()
        view.radio[0].set_value("CVAT XML").run()
        view.checkbox[0].check().run()
        self.assertFalse(view.exception)
        by_label = {m.label: m.value for m in view.metric}
        self.assertEqual(by_label, {"Files checked": "1", "Invalid annotations": "1", "Distinct classes": "2"})
