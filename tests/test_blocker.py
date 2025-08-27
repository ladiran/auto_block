import os
import unittest
from unittest.mock import patch
import tempfile
import shutil

# Add src to path to be able to import blocker
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

import blocker

class TestBlocker(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.hosts_file = os.path.join(self.test_dir, 'hosts')
        with open(self.hosts_file, 'w') as f:
            f.write("127.0.0.1 localhost\n")
        self.test_domains = ["example.com", "test.org"]

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    @patch('blocker.check_permissions', return_value=None)
    @patch('blocker.get_hosts_path')
    def test_block_and_unblock_domains(self, mock_get_hosts_path, mock_check_permissions):
        mock_get_hosts_path.return_value = self.hosts_file

        # Test blocking
        blocker.block_domains(self.test_domains)

        with open(self.hosts_file, 'r') as f:
            content = f.read()

        self.assertIn(blocker.START_MARKER, content)
        self.assertIn(blocker.END_MARKER, content)
        for domain in self.test_domains:
            self.assertIn(f"{blocker.REDIRECT_IP} {domain}", content)

        # Test unblocking
        blocker.unblock_domains()
        with open(self.hosts_file, 'r') as f:
            content = f.read()

        self.assertNotIn(blocker.START_MARKER, content)
        self.assertNotIn(blocker.END_MARKER, content)
        for domain in self.test_domains:
            self.assertNotIn(f"{blocker.REDIRECT_IP} {domain}", content)
        self.assertIn("127.0.0.1 localhost", content)


if __name__ == '__main__':
    unittest.main()
