# reverse a list without using reverse().

numbers = [10, 20, 30, 40]
result=[]

for num in numbers:
    result.insert(0, num)

print(result)
