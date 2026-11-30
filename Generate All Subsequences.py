def subsequences(s, i, result):
    if i == len(s):
        print(result)
        return

    subsequences(s, i + 1, result)
    subsequences(s, i + 1, result + s[i])

s = input()
subsequences(s, 0, "")
