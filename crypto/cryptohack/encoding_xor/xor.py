from pwn import *

s = [ord(i) for i in "lable"]
n = 13
res = []

for i in s:
    res.append(xor(n, i))

print(res)