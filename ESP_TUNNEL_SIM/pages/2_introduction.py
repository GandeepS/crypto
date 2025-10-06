import streamlit as st
st.title("Introduction")
st.write("""
## What is IPsec?
IPsec (Internet Protocol Security) is a suite of protocols for securing IP communications by authenticating and encrypting each IP packet in a data stream. It is widely used for VPNs (Virtual Private Networks).

## What is ESP?
Encapsulating Security Payload (ESP) is a core protocol in IPsec that provides confidentiality, data origin authentication, connectionless integrity, and anti-replay protection. ESP can operate in two modes: Transport and Tunnel. This simulation focuses on Tunnel Mode, where the entire original IP packet is encrypted and encapsulated in a new IP packet.
""")
