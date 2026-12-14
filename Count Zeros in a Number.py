def zeros(n):
    if n == 0:
        return 0
    return (1 if n % 10 == 0 else 0) + zeros(n // 10)

n = abs(int(input()))

if n == 0:
    print(1)
else:
    print(zeros(n))
