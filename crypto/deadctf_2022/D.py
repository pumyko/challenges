# rsa, find the key

p = 1049
q = 2063
e = 777887

n = p * q
t = (p - 1) * (q - 1)
d = pow(e, -1, t)

print(f"flag{{d-{d}}}")

# decrypt mes with d 

c = [992478, 1726930, 1622358, 1635603, 1385290]
m = ""
for i in c:
    m += str(pow(i, d, n))

print()
print((f"message: {m}"))
# 7 8 15 19 20 = ghost
print("flag{ghost}")