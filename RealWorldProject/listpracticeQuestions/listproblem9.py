# combine two employees ID lists and remove duplicates

list1=[101, 102, 103, 104]
list2=[103, 104, 105, 106]

combined = list1+list2

result = []

for emp_id in combined:
    if emp_id not in result:
        result.append(emp_id)

print(result)