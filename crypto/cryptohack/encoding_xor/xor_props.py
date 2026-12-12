from binascii import unhexlify

def xor_to_str(s1, s2):
    if len(s1) != len(s2):
        raise("XOR EXCEPTION: Strings are not of equal length!")

    return ''.join(format(int(a, 16) ^ int(b, 16), 'x') for a,b in zip(s1, s2))


k1 = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"

k2 = xor_to_str(k1, "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e")

k3 = xor_to_str(k2, "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1")

k4 = xor_to_str(k1, xor_to_str(k2, k3))

flag  = xor_to_str(k4, "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf")

print(unhexlify(flag).decode())