
def find_max(num):
    max_value = num[0]
    for n in num:
        if n > max_value:
            max_value = n
    return max_value

num = [-20, -10, -5]
print(find_max(num))

















