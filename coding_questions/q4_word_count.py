def countfind(s):
    # words = s.split()
    # return len(words)
    count = 0
    in_word = False
    for ch in s:
        if ch != ' ' and not in_word:
            count += 1
            in_word = True
        elif ch == ' ':
            in_word = False
    return count

s=input("enter string")
print(countfind(s))