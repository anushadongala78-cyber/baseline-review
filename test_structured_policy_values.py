import unittest
from baseline import compare


class ChangeTests(unittest.TestCase):
    def test_structured_value_semantics(self):
        policy = {'a.rules': {'enabled': True, 'stages': ['record', 'review']}}
        same = {'a': {'rules': {'stages': ['record', 'review'], 'enabled': True}}}
        reordered = {'a': {'rules': {'stages': ['review', 'record'], 'enabled': True}}}
        numeric = {'a': {'rules': {'stages': ['record', 'review'], 'enabled': 1}}}
        self.assertEqual(compare(policy, same), [])
        self.assertEqual(compare(policy, reordered)[0]['status'], 'mismatch')
        self.assertEqual(compare(policy, numeric)[0]['status'], 'mismatch')
