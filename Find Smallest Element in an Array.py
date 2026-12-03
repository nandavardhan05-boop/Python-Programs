def smallest(a, n):
    if n == 1:
        return a[0]
    return min(a[n-1], smallest(a, n-1))

a = list(map(int, input().split()))
print(smallest(a, len(a)))
