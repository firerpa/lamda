import unittest
from io import BytesIO
from unittest.mock import Mock

from lamda.client import Device
from lamda.exceptions import UiObjectNotFoundException


class FakeOcrBackend:
    def ocr(self, image):
        return [([(0, 0), (10, 10)], "OK", 0.99)]


class OcrIndexTest(unittest.TestCase):
    def setUp(self):
        self.device = Device.__new__(Device)
        self.device.proxy = Mock()
        self.device.proxy.return_value.screenshot.return_value = BytesIO()
        self.device.setup_ocr_backend(FakeOcrBackend)

    def test_out_of_range_index_is_treated_as_missing(self):
        for index in (1, -2):
            with self.subTest(index=index):
                result = self.device.ocr(index=index, text="OK")
                self.assertFalse(result.exists())
                with self.assertRaises(UiObjectNotFoundException):
                    result.info()

    def test_negative_index_can_select_a_match_from_the_end(self):
        result = self.device.ocr(index=-1, text="OK")
        self.assertEqual(result.info()["text"], "OK")
