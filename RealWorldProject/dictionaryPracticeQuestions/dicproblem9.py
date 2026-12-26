#extrac emp earnig more than 9k

emp_details=[
    {"name":"Shakthi", 
     "salary":5000},
    {"name":"Rishav", 
     "salary":9000},
    {"name":"Maya", 
     "salary":10000}
]

result =[]

for m in emp_details:
    if m["salary"]>9000:
        result.append(m)

print(result)