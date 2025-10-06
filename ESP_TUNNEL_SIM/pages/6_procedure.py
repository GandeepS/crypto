import streamlit as st
st.title("Procedure")
st.write("""
📝 **Procedure**

Step-by-Step Guide to Run ESP Tunnel Mode Encryption/Decryption

---

🔧 **Prerequisites**
```bash
pip install streamlit cryptography
```

---

📋 **Step 1: Setup and Key/IV Generation**
1. Navigate to the **Simulation** page.
2. Enter the Source and Destination IP addresses (these will be used in the IPv4 header).
3. Choose or enter:
	- A 16-byte (32 hex characters) AES key (for encryption)
	- A 16-byte (32 hex characters) IV (Initialization Vector)
	- You can use any secure random generator to create these, e.g.:
	  ```python
	  import os
	  key = os.urandom(16)
	  iv = os.urandom(16)
	  print(key.hex(), iv.hex())
	  ```

---

🔒 **Step 2: Encryption Process**
1. In the **Encrypt** tab, enter your plaintext message (payload).
2. Click the **Encrypt** button.
3. The application will:
	- Apply PKCS7 padding to your message
	- Encrypt the payload using AES in CBC mode (ESP style)
	- Build an IPv4 header for the ESP packet
	- Display the ciphertext (hex), IPv4 header (hex), and the full ESP packet (header + ciphertext)
4. Copy the ciphertext for decryption if needed.

---

🔓 **Step 3: Decryption Process**
1. In the **Decrypt** tab, paste the ciphertext (hex) you want to decrypt.
2. Ensure you use the same key and IV as for encryption.
3. Click the **Decrypt** button.
4. The application will:
	- Convert the hex string to bytes
	- Decrypt the ciphertext using AES-CBC
	- Remove PKCS7 padding
	- Display the original plaintext

---

📦 **Step 4: Understanding ESP Tunnel Mode**
- Try encrypting different payloads and observe how the ciphertext and ESP packet change.
- Note that in Tunnel Mode, the entire original IP packet is encrypted and encapsulated in a new IP packet.
- This simulation demonstrates the confidentiality and encapsulation features of ESP.

---

💻 **Code Implementation Example (ESP Tunnel Mode)**
```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from Crypto.Util.Padding import pad, unpad

# Key and IV (16 bytes each)
key = b'0011223344556677'
iv = b'0102030405060708'

# Encryption
def encrypt_esp_cbc(plaintext, key, iv):
	 cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
	 encryptor = cipher.encryptor()
	 padded = pad(plaintext.encode(), 16)
	 ciphertext = encryptor.update(padded) + encryptor.finalize()
	 return ciphertext

# Decryption
def decrypt_esp_cbc(ciphertext, key, iv):
	 cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
	 decryptor = cipher.decryptor()
	 padded = decryptor.update(ciphertext) + decryptor.finalize()
	 plaintext = unpad(padded, 16)
	 return plaintext.decode()

# Example usage
plaintext = "Hello, ESP Tunnel Mode!"
ciphertext = encrypt_esp_cbc(plaintext, key, iv)
decrypted = decrypt_esp_cbc(ciphertext, key, iv)

print(f"Plaintext: {plaintext}")
print(f"Ciphertext (hex): {ciphertext.hex()}")
print(f"Decrypted: {decrypted}")
```

---

For more, see the Simulation page and try your own values!
""")
