from Crypto.PublicKey import RSA

with open("../CTF/crypto/cryptohack/data_formats/key.pem", "rb") as f:
    key = RSA.import_key(f.read())

n = key.n
e = key.e
d = key.d

print("N: ", n)
print()
print("E: ", e)
print()
print("D: ", d)


