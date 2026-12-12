# caesars cypher
nums = [3,6,8,6,5,2,6,8,1,4,5,1,8]
chars = "guvzqgzpfvtvb"

res = "".join(
    chr((ord(c) - 97 - n) % 26 + 97)
    for c, n in zip(chars, nums)
)
    
print(res)

# falg{dontletherout}