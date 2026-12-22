#Extract even numbers

num = [1,2,3,4,5,6,7,8]
even=[]

for numbers in num:
    if numbers % 2 == 0:
        even.append(numbers)

print(even)