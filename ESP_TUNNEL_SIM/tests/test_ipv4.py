import unittest
from network.ipv4 import build_ipv4_header

class TestIPv4(unittest.TestCase):
    def test_header_length(self):
        header = build_ipv4_header('192.168.1.1', '192.168.1.2', 32)
        self.assertEqual(len(header), 20)

if __name__ == '__main__':
    unittest.main()
