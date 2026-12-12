import string

flag = []

with open("message") as file:

    contents = file.read()
    nums = [int(val) for val in contents.split()]

    for num in nums:
        modulus = pow(num, -1, 41)
        print(modulus)
        
        if modulus in range(1, 27):
            flag.append(string.ascii_uppercase[modulus])
        elif modulus in range(27, 37):
            flag.append(string.digits[modulus - 27])
        else:
            flag.append("_")

print("picoCTF{%s}" % "".join(flag))