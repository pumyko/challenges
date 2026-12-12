from cryptography import x509

with open("../CTF/crypto/cryptohack/data_formats/key.der", "rb") as f:
    cert = x509.load_der_x509_certificate(f.read())

modulus = cert.public_key().public_numbers().n

print(modulus)


'''
openssl x509 -inform DER -in ../CTF/crypto/cryptohack/data_formats/key.der -noout -modulus
echo "ibase=16; B4CFD15E3329EC0BCFAE76F5FE..." | bc
'''