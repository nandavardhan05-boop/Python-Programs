def remove(s, ch):
    if len(s) == 0:
        return ""
    if s[0] == ch:
        return remove(s[1:], ch)
    return s[0] + remove(s[1:], ch)

s = input()
ch = input()
print(remove(s, ch))
