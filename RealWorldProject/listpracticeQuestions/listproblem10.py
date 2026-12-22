#Find transaction above 10000 and calculate their total

transaction = [1000, 20000, 10000, 9000]

filtered=[]

for amount in transaction:
    if amount > 10000:
        filtered.append(amount)

print(filtered)
print(sum(filtered))