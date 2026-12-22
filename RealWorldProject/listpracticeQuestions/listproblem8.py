#seperate postive and negative, zero values

numbers=[10, -5, 20, -8, 0, 15, 0]

positive=[]
negative =[]
zeros=[]

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)
    else:
        zeros.append(num)

print("postive numbers are:", positive)
print("negative numbers are:", negative)
print("Zeros in the list:", zeros)