from binascii import unhexlify

def sing_byte_xor(key, input):
    output = b''
    for b in input:
        output += bytes([key ^ b])
    try:
        return output.decode("utf-8")
    except:
        return "ERROR: invalid continuation byte"

s = unhexlify("73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d")
res = {}

for i in range(256):
    res[i] = sing_byte_xor(i , s)

print([i for i in res.values() if "crypto" in i])