import io
import unittest

from lamda.client import OcrEngine, CustomOcrBackend


class NegativeBoxBackend(CustomOcrBackend):
    def __init__(self):
        pass
    def ocr(self, image):
        box = [[-3.0, -2.0], [50.0, -2.0], [50.0, 30.0], [-3.0, 30.0]]
        return [(box, "Hello", 0.9)]


class OcrBoundTest(unittest.TestCase):
    def test_negative_box_coordinates_are_clamped(self):
        engine = OcrEngine(NegativeBoxBackend)
        items = engine.ocr(io.BytesIO(b""))
        self.assertEqual(len(items), 1)
        bound = items[0]["bound"]
        self.assertEqual((bound.left, bound.top), (0, 0))
        self.assertEqual((bound.right, bound.bottom), (50, 30))


if __name__ == "__main__":
    unittest.main()
