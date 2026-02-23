numbers = [1, 2, 3, 4, 5]
for i in range(len(numbers) - 1, -1, -1):
    if numbers[i] % 2 == 0:
        numbers.pop(i)
print(numbers)


# numbers = [1, 2, 3, 4, 5]
# i = 0
# while i < len(numbers):
#     if numbers[i] % 2 == 0:
#         numbers.pop(i)
#     else:
#         i += 1
# print(numbers)
