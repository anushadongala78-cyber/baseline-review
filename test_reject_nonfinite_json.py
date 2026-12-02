import unittest
import json
from baseline import reject_constant


class ChangeTests(unittest.TestCase):
    def test_nonfinite_values_are_rejected(self):
        for token in ['NaN', 'Infinity', '-Infinity']:
            with self.subTest(token=token), self.assertRaisesRegex(ValueError, 'non-finite'):
                json.loads(token, parse_constant=reject_constant)
