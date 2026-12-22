#Find the second highest unique salary without sort

sal =[1000, 30000, 40000, 45000, 35000]

unique=list(set(sal))


unique.remove(max(unique))
print("Second highest salary is:",max(unique))

