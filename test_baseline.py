import unittest
from baseline import compare


class BaselineTests(unittest.TestCase):
    def test_distinguishes_missing_mismatch_and_match(self):
        self.assertEqual(compare({'a.enabled': True, 'a.limit': 15, 'b.active': True}, {'a': {'enabled': 1, 'limit': 15}}),
                         [{'path': 'a.enabled', 'status': 'mismatch'}, {'path': 'b.active', 'status': 'missing'}])

    def test_invalid_policy_path_is_rejected(self):
        with self.assertRaises(ValueError):
            compare({'a..b': True}, {})
