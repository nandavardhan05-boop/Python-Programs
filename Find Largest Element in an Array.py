def largest(a, n):
    if n == 1:
        return a[0]
    return max(a[n-1], largest(a, n-1))

a = list(map(int, input().split()))
print(largest(a, len(a)))
