def gcd(a, b):
    if b == 0:
        return abs(a)
    return gcd(b, a % b)

a, b = map(int, input().split())

if a == 0 or b == 0:
    print(0)
else:
    print(abs(a*b) // gcd(a, b))
