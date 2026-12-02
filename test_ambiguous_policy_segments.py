import unittest
from baseline import compare


class ChangeTests(unittest.TestCase):
    def test_surrounding_whitespace_is_invalid(self):
        for path in [' audit.enabled', 'audit. enabled', 'audit.enabled ']:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'whitespace'):
                compare({path: True}, {})
