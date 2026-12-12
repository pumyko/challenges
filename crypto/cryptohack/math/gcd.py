from math import gcd

a = 66528
b = 52920

def custom_gcd(x, y):
    if x < y:
        return custom_gcd(y, x)

    while y != 0:
        (x, y) = (y, x % y)

    print(x)

custom_gcd(a, b)

print(gcd(a, b))