def hanoi(n, source, target, helper):
    if n == 0:
        return

    hanoi(n - 1, source, helper, target)
    print(source, "->", target)
    hanoi(n - 1, helper, target, source)

n = int(input())
hanoi(n, "A", "C", "B")
