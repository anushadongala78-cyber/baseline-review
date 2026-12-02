import unittest
from baseline import compare


class ChangeTests(unittest.TestCase):
    def test_mixed_python_keys_fail_before_sorting(self):
        with self.assertRaisesRegex(ValueError, 'policy paths must be strings'):
            compare({'valid': True, 3: 'invalid'}, {})
