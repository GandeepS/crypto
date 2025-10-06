import streamlit as st
st.title("Theory")
st.write("""
## ESP Tunnel Mode Theory

### ESP Packet Structure
- **Security Parameters Index (SPI):** Identifies the security association.
- **Sequence Number:** Protects against replay attacks.
- **Payload Data:** The encrypted data (e.g., the original IP packet).
- **Padding, Pad Length, Next Header:** For block alignment and protocol identification.
- **Integrity Check Value (optional):** For authentication.

### AES-CBC Encryption
AES (Advanced Encryption Standard) in CBC (Cipher Block Chaining) mode is used to encrypt the payload. CBC mode ensures that identical plaintext blocks produce different ciphertext blocks, improving security.

### Tunnel Mode
In Tunnel Mode, the entire original IP packet is encrypted and encapsulated in a new IP packet with a new header. This is commonly used for VPNs.
""")
