import unittest
import json
from baseline import unique_object


class ChangeTests(unittest.TestCase):
    def test_duplicate_nested_key_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate JSON setting'):
            json.loads('{"audit":{"enabled":true,"enabled":false}}', object_pairs_hook=unique_object)
