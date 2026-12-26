import copy
import unittest

from lamda.types import AttributeDict


class AttributeDictTest(unittest.TestCase):
    def test_attribute_access(self):
        d = AttributeDict(a=1)
        self.assertEqual(d.a, 1)
        d.b = 2
        self.assertEqual(d["b"], 2)

    def test_missing_attribute_raises_attribute_error(self):
        d = AttributeDict(a=1)
        self.assertFalse(hasattr(d, "missing"))
        self.assertIsNone(getattr(d, "missing", None))
        with self.assertRaises(AttributeError):
            d.missing

    def test_deepcopy(self):
        d = AttributeDict(a=[1])
        c = copy.deepcopy(d)
        self.assertEqual(c, d)
        self.assertIsNot(c["a"], d["a"])


if __name__ == "__main__":
    unittest.main()
