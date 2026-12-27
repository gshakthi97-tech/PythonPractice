# Employees earning above 5000

def filter_emp(employee):
    result=[]

    for s in employee:
        if s["salary"] > 5000:
            result.append(s)

    return result

employee =[
    {
        "name":"Shakthi",
     "salary":6000
     },
     {
         "name":"Rishav",
         "salary":1000
     },
     {
         "name":"Deepa",
         "salary":10000
     }
]

print(filter_emp(employee))