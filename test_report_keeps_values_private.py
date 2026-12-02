import unittest
from baseline import compare


class ChangeTests(unittest.TestCase):
    def test_report_includes_only_the_path_and_status(self):
        finding, = compare({'service.label': 'sample-secret-expected'}, {'service': {'label': 'sample-secret-actual'}})
        self.assertEqual(finding, {'path': 'service.label', 'status': 'mismatch'})
