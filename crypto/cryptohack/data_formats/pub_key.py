from cryptography.hazmat.primitives import serialization

with open("/home/neko/Desktop/CTF/crypto/cryptohack/data_formats/bruce_rsa.pub", "rb") as f:
    pub_key = serialization.load_ssh_public_key(f.read())

numbers = pub_key.public_numbers()

print("modulus: ", numbers.n)