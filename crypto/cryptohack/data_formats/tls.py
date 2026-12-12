# convert .pem into .der format than cakcukate sha256 fingerprint
# openssl pkey -pubin -in pubkey.pem -outform DER | openssl dgst -sha256

import hashlib
from cryptography.hazmat.primitives import serialization

# if .der
# der_bytes = open("/home/neko/Desktop/CTF/crypto/cryptohack/data_formats/tls.pem", "rb").read()

# if .pem
pem_bytes = open("/home/neko/Desktop/CTF/crypto/cryptohack/data_formats/tls.pem", "rb").read()
pub_key = serialization.load_pem_public_key(pem_bytes)
der_bytes = pub_key.public_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)

fingerprint_hex = hashlib.sha256(der_bytes).hexdigest()
print(fingerprint_hex)

