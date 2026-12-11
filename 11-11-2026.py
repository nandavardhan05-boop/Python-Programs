def sorted_array(a, n):
    if n <= 1:
        return True
    if a[n-1] < a[n-2]:
        return False
    return sorted_array(a, n-1)

a = list(map(int, input().split()))
print(sorted_array(a, len(a)))
