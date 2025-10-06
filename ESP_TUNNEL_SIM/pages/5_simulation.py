
import streamlit as st
from encryption.esp import ESP
from network.ipv4 import build_ipv4_header
from utils import bytes_to_hex, hex_to_bytes

st.title("ESP Tunnel Mode Simulation")
st.write("""
This page allows you to simulate ESP Tunnel Mode encryption, decryption, and packet encapsulation.
""")

src_ip = st.text_input("Source IP", "192.168.1.1")
dst_ip = st.text_input("Destination IP", "192.168.1.2")
key_hex = st.text_input("AES Key (hex, 16 bytes)", "00112233445566778899aabbccddeeff")
iv_hex = st.text_input("AES IV (hex, 16 bytes)", "0102030405060708090a0b0c0d0e0f10")

tab1, tab2 = st.tabs(["Encrypt", "Decrypt"])

with tab1:
	st.subheader("Encrypt Payload")
	plaintext = st.text_area("Payload (text)", value="", key="enc")
	if st.button("Encrypt", key="encrypt_btn"):
		try:
			key = hex_to_bytes(key_hex)
			iv = hex_to_bytes(iv_hex)
			esp = ESP(key, iv)
			payload_bytes = plaintext.encode()
			ciphertext = esp.encrypt(payload_bytes)
			st.write(f"Ciphertext (hex): {bytes_to_hex(ciphertext)}")

			# Build IPv4 header for ESP packet
			ipv4_header = build_ipv4_header(src_ip, dst_ip, len(ciphertext))
			st.write("IPv4 Header (hex):", bytes_to_hex(ipv4_header))
			st.write("ESP Packet (IPv4 header + ESP ciphertext):", bytes_to_hex(ipv4_header + ciphertext))
		except Exception as e:
			st.error(f"Error: {e}")

with tab2:
	st.subheader("Decrypt Ciphertext")
	ciphertext_hex = st.text_area("Ciphertext (hex)", "", key="dec")
	if st.button("Decrypt", key="decrypt_btn"):
		try:
			key = hex_to_bytes(key_hex)
			iv = hex_to_bytes(iv_hex)
			esp = ESP(key, iv)
			ciphertext = hex_to_bytes(ciphertext_hex.strip())
			decrypted = esp.decrypt(ciphertext)
			st.write(f"Decrypted text: {decrypted.decode(errors='replace')}")
		except Exception as e:
			st.error(f"Error: {e}")
