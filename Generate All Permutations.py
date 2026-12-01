def permute(s, result=""):
    if len(s) == 0:
        print(result)
        return

    for i in range(len(s)):
        permute(s[:i] + s[i+1:], result + s[i])

s = input()
permute(s)
