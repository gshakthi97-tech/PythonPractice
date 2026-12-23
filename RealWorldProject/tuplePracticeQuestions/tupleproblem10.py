#calc transaction amount

trans = ((101, 100), (102, 200), (103, 300))

total = 0

for c in trans:
    total+=c[1]

print("total:", total)