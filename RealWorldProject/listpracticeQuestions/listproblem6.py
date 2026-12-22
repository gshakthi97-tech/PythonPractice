#remove duplicates while preserving order

numbers = [10, 20, 10, 30, 20, 40, 50, 60]

result =[]

for num in numbers:
    if num not in result:
        result.append(num)

print(result)