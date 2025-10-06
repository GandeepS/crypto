import unittest
from encryption.esp import ESP

class TestESP(unittest.TestCase):
    def test_encrypt_decrypt(self):
        key = b'0123456789abcdef'
        iv = b'abcdef9876543210'
        esp = ESP(key, iv)
        plaintext = b'hello world!'
        ciphertext = esp.encrypt(plaintext)
        decrypted = esp.decrypt(ciphertext)
        self.assertEqual(decrypted, plaintext)

if __name__ == '__main__':
    unittest.main()
