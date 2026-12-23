#check if col exists 

col = ("name", "salary", "department", "status")

required_colums = "salary"

if required_colums in col:
    print("col exists")
else:
    print("col missing")